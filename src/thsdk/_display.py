"""将已取得的查询结果格式化为终端表格。"""

from __future__ import annotations

import builtins
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import fields as record_fields
from shutil import get_terminal_size
from threading import RLock
from typing import Any, TextIO

from . import models
from ._records import QuoteRecord, encode_record


_DISPLAY_LOCK = RLock()
_BOOKS = (models.QuoteOrderBook, models.SuperOrderBookSnapshot)
_SECURITIES = (models.ResolvedSecurity, models.SecurityCandidate, models.SecurityItem)
_Row = dict[str, Any]


def _columns(record: Mapping[Any, Any], prefix: str = "") -> _Row:
    columns = {}
    for name, value in record.items():
        label = f"{prefix}{name}"
        if isinstance(value, Mapping) and value:
            columns.update(_columns(value, f"{label}."))
        else:
            columns[label] = value
    return columns


def _identity(full_code: str = "", code: str = "", market: str = "") -> dict[str, str]:
    full_code, code, market = full_code.strip(), code.strip(), market.strip().upper()
    if len(full_code) > 4 and full_code[:4].isalpha():
        market, code = market or full_code[:4].upper(), code or full_code[4:]
    elif market and code:
        full_code = market + code
    return {"full_code": full_code, "code": code, "market": market}


def _rows(items: Iterable[Any], column: str = "值") -> Iterator[_Row]:
    for item in items:
        data = encode_record(item)
        if isinstance(item, _BOOKS):
            bids, asks = data.pop("bids"), data.pop("asks")
            if not bids and not asks:
                yield data
            for side, levels in (("买", bids), ("卖", asks)):
                for level, quote in enumerate(levels or (), start=1):
                    yield {
                        **data, "方向": side, "档位": level,
                        "委托价": quote["price"], "委托量": quote["volume"],
                    }
        elif isinstance(data, Mapping):
            if isinstance(item, _SECURITIES):
                identity = _identity(item.ths_code or item.full_code)
                identity["full_code"] = item.full_code or identity["full_code"]
                data.update(identity)
            yield _columns(data)
        else:
            yield {column: data}


def _wencai_rows(result: models.WencaiQueryResult) -> Iterator[_Row]:
    labels = {
        (field.index, field.timestamp): (
            field.display_name or field.show_name or field.index_name or field.query_key
        ).strip()
        for field in result.fields or ()
    }
    pool = {
        match.ths_code.upper(): _identity(match.ths_code)
        for match in result.securities or () if match.ths_code
    }
    pool_order = list(pool)
    by_code: dict[str, str | None] = {}
    for full_code, identity in pool.items():
        code = identity["code"].upper()
        if code:
            by_code[code] = None if code in by_code else full_code

    rows: dict[str | tuple[str, str] | int, _Row] = {}
    for index, row in enumerate(result.rows or ()):
        identity = _identity(
            row.ths_code or row.full_code or "",
            (row.code or "").upper(),
            row.market or "",
        )
        full_code, code = identity["full_code"].upper(), identity["code"].upper()
        pool_key = full_code if full_code in pool else by_code.get(code)
        if not full_code and not code and index < len(pool_order):
            pool_key = pool_order[index]
        values = dict(pool.get(pool_key or "", identity))
        values.update({name: value for name, value in identity.items() if value})
        for cell in row.cells or ():
            if cell.name.strip() == "code":
                continue
            label = (labels.get((cell.key_index or 0, cell.timestamp or "")) or cell.name).strip()
            if label:
                values[label] = cell.value
        key = full_code or pool_key or ((code, identity["market"]) if code else index)
        rows.setdefault(key, values)
    for full_code, identity in pool.items():
        rows.setdefault(full_code, identity)
    yield from rows.values()


def _sections(result: Any) -> Iterator[tuple[str, Iterable[_Row], bool]]:
    if isinstance(result, _BOOKS + _SECURITIES + (models.KLine,)):
        yield "", _rows((result,)), isinstance(result, models.KLine)
    elif isinstance(result, (list, tuple)):
        yield "", _rows(result), bool(result) and all(isinstance(row, models.KLine) for row in result)
    elif isinstance(result, models.WencaiQueryResult):
        yield "", ({"query": result.query},), False
        if result.fields:
            yield "fields", _rows(result.fields), False
        yield "rows", _wencai_rows(result), False
    else:
        data = result
        if isinstance(result, QuoteRecord):
            data = {
                field.metadata.get("json", field.name): getattr(result, field.name)
                for field in record_fields(result)
            }
        details = {name: value for name, value in data.items() if not isinstance(value, (list, tuple))}
        if details:
            yield "", _rows((details,)), False
        for name, value in data.items():
            if isinstance(value, (list, tuple)):
                yield str(name), _rows(value, str(name)), False


def _render(result: Any, fields: list[str] | None, max_rows: int | None) -> str:
    if result is None or (isinstance(result, (Mapping, list, tuple)) and not result):
        return "无数据"
    try:
        import pandas as pd
    except ModuleNotFoundError as exc:
        if exc.name != "pandas":
            raise
        raise ImportError("表格打印需要 pandas，请安装 `thsdk[pandas]`") from exc

    frames = []
    for section, rows, time_index in _sections(result):
        frame = pd.DataFrame(rows, dtype=object)
        if time_index:
            time = frame["time"].astype(str)
            if time.str.fullmatch(r"\d{8}").all():
                dates = pd.to_datetime(time, format="%Y%m%d", errors="coerce")
                if dates.notna().all():
                    frame["time"] = dates
            frame = frame.set_index("time")
        frames.append((section, frame))

    if fields is not None:
        available = {column for _, frame in frames for column in frame.columns}
        missing = [field for field in fields if field not in available]
        if available and missing:
            raise ValueError(f"返回结果缺少字段: {', '.join(missing)}")

    width = get_terminal_size(fallback=(120, 24)).columns
    blocks = []
    with _DISPLAY_LOCK, pd.option_context("display.unicode.east_asian_width", True):
        for section, frame in frames:
            columns = None if fields is None else [field for field in fields if field in frame.columns]
            if frame.empty:
                blocks.append(f"{section}\n无数据" if section else "无数据")
            elif columns is None or columns:
                output = frame.where(frame.notna(), "—").to_string(
                    columns=columns, index=frame.index.name == "time", line_width=width,
                    max_rows=max_rows, max_colwidth=min(48, max(12, width // 2 - 2)),
                    show_dimensions="truncate",
                )
                blocks.append(f"{section}\n{output}" if section and section not in frame else output)
    return "\n\n".join(blocks) or "无数据"


def print(
    *objects: Any,
    sep: str | None = " ",
    end: str | None = "\n",
    file: TextIO | None = None,
    flush: bool = False,
    fields: Iterable[str] | None = None,
    title: str | None = None,
    max_rows: int | None = 30,
) -> None:
    """打印查询结构体的 pandas 表格，普通值遵循内置 print 的输出方式。"""
    columns = list(fields) if fields is not None else None
    output = [
        _render(item, columns, max_rows)
        if isinstance(item, (QuoteRecord, Mapping, list, tuple)) or (item is None and len(objects) == 1)
        else item
        for item in objects
    ]
    if title and output:
        output[0] = f"{title}\n\n{output[0]}"
    elif title:
        output.append(title)
    builtins.print(*output, sep=sep, end=end, file=file, flush=flush)
