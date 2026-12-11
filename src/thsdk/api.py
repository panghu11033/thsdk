from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import date, datetime
from typing import Any
from zoneinfo import ZoneInfo

from . import models, quotes
from ._market_time import _SHANGHAI, ths_time_to_datetime
from ._records import QuoteRecord
from .session import _get_client


_PERIODS = {
    "1m": 0x3001,
    "5m": 0x3005,
    "15m": 0x300F,
    "30m": 0x301E,
    "60m": 0x303C,
    "120m": 0x3078,
    "day": 0x4000,
    "daily": 0x4000,
    "1d": 0x4000,
    "week": 0x5001,
    "weekly": 0x5001,
    "month": 0x6001,
    "monthly": 0x6001,
    "quarter": 0x6003,
    "year": 0x7001,
}

_ADJUSTMENTS = {
    None: 0,
    "": 0,
    "none": 0,
    "pre": 1,
    "forward": 1,
    "post": 2,
    "backward": 2,
}

# 美股股票行情前缀和 Go 运行组件使用的实际美股市场代码。
_US_STOCK_PREFIXES = ("UNQ", "UNY", "UUSA", "UUSD")
_US_INDEX_CODES = frozenset({"UFIIDJI", "UFIIIXIC", "UFIINYA", "UFIISPX", "UFIIXAX"})
_UK_MARKETS = frozenset({"UEUA", "UEUI"})


def auth(
    username: str | None = None,
    password: str | None = None,
    mac: str | None = None,
) -> bool:
    """按显式凭据、环境变量、已有会话、临时账户的顺序完成认证。"""
    return _get_client().auth(username, password, mac)


def auth_qrcode(
    *,
    timeout: float = 120,
    poll_interval: float = 1,
) -> bool:
    """优先恢复已有会话；需要时直接显示二维码和地址并等待扫码。"""
    return _get_client().auth_qrcode(timeout=timeout, poll_interval=poll_interval)


def logout() -> None:
    """退出当前账号并删除当前目录中可复用的会话文件。"""
    _get_client().logout()


def _security(value: str | dict[str, Any]) -> dict[str, str]:
    if isinstance(value, dict):
        code = str(value.get("code") or "").strip()
        market = str(value.get("market") or "").strip().upper()
        if not code or len(market) != 4 or not market.isalpha():
            raise ValueError("security 字典必须包含 code 和四位 market")
        return {"code": code, "market": market}

    if not isinstance(value, str) or not value.strip():
        raise ValueError("证券代码必须是非空字符串")
    full_code = value.strip()
    market, code = full_code[:4].upper(), full_code[4:]
    if len(market) != 4 or not market.isalpha() or not code:
        raise ValueError("请使用完整证券代码，例如 USHA600519 或 USZA300033")
    return {"code": code, "market": market}


def _market(value: str) -> str:
    market = str(value).strip().upper()
    if len(market) != 4 or not market.isalpha():
        raise ValueError("市场代码必须是四位字母，例如 USHA 或 USZA")
    return market


def _markets(value: str | Iterable[str] | None) -> list[str] | None:
    if value is None:
        return None
    if isinstance(value, str):
        values = [item for item in value.replace(",", " ").split() if item]
    else:
        values = list(value)
    if not values:
        return None
    return [_market(item) for item in values]


def _date_number(value: str | date | datetime | int | None) -> int | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return int(value.strftime("%Y%m%d"))
    if isinstance(value, date):
        return int(value.strftime("%Y%m%d"))
    if isinstance(value, int):
        text = str(value)
    else:
        text = str(value).strip().replace("-", "")
    if len(text) != 8 or not text.isdigit():
        raise ValueError("日期必须为 YYYY-MM-DD、YYYYMMDD、date 或 datetime")
    return int(text)


def _date_text(value: str | date | datetime | int | None) -> str:
    if value == "0":
        return "0"
    number = _date_number(value)
    return "0" if number is None else str(number)


def _datetime_text(value: str | date | datetime) -> str:
    if isinstance(value, datetime):
        parsed = value
    elif isinstance(value, date):
        parsed = datetime.combine(value, datetime.min.time())
    else:
        text = str(value).strip().replace("Z", "+00:00")
        try:
            parsed = datetime.fromisoformat(text)
        except ValueError as exc:
            raise ValueError("时间必须是 datetime、date 或 ISO 8601 字符串") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=_SHANGHAI)
    return parsed.isoformat()


def _ths_code(security: str | dict[str, Any]) -> str:
    value = _security(security)
    return value["market"] + value["code"]


def _ths_codes(securities: str | dict[str, Any] | Sequence[str | dict[str, Any]]) -> list[str]:
    if isinstance(securities, (str, dict)):
        return [_ths_code(securities)]
    if not securities:
        raise ValueError("证券代码不能为空")
    return [_ths_code(item) for item in securities]


def method_inventory() -> tuple[str, ...]:
    """返回当前 Python 绑定声明的 C ABI 业务方法名称。"""
    return tuple(quotes.__all__)


def get_price(
    security: str | dict[str, Any],
    start_date: str | date | datetime | int | None = None,
    end_date: str | date | datetime | int | None = None,
    frequency: str = "daily",
    fields: None = None,
    fq: str | None = "pre",
    count: int | None = None,
) -> list[models.KLine] | None:
    """查询一只证券的完整 K 线。打印时可用 thsdk.print 的 fields 参数选列。"""
    if fields is not None:
        raise TypeError("请使用 thsdk.print(result, fields=...) 选择显示列")
    period = _PERIODS.get(str(frequency).lower())
    if period is None:
        raise ValueError(f"不支持的 frequency: {frequency}")
    adjustment = _ADJUSTMENTS.get(None if fq is None else str(fq).lower())
    if adjustment is None:
        raise ValueError(f"不支持的 fq: {fq}")
    if count is not None and (start_date is not None or end_date is not None):
        raise ValueError("count 不能与 start_date/end_date 同时使用")
    if (start_date is None) != (end_date is None):
        raise ValueError("start_date 和 end_date 必须同时提供")
    if count is not None:
        if count <= 0:
            raise ValueError("count 必须大于 0")
        start, end = -int(count), 0
    elif start_date is not None:
        if str(frequency).lower().endswith("m"):
            raise ValueError("分钟 K 线的日期范围暂不支持；请改用 count")
        start = _date_number(start_date)
        end = _date_number(end_date)
    else:
        start, end = -1, 0

    rows = quotes.k_lines(
        ths_code=_ths_code(security),
        start=start,
        end=end,
        adjust=adjustment,
        period=period,
    )
    if count is not None and rows is not None:
        return rows[-int(count) :]
    return rows


def klines(
    ths_code: str | dict[str, Any],
    start_time: str | date | datetime | int | None = None,
    end_time: str | date | datetime | int | None = None,
    adjust: str = "",
    interval: str = "day",
    count: int | None = None,
) -> list[models.KLine] | None:
    """使用传统参数名查询 K 线。"""
    if count is None and start_time is None and end_time is None:
        count = 100
    return get_price(
        ths_code,
        start_date=start_time,
        end_date=end_time,
        frequency=interval,
        fq=adjust,
        count=count,
    )


@dataclass(frozen=True, slots=True, kw_only=True)
class IntradayPoint(QuoteRecord):
    """表示北京时间的分时行情点。"""

    #: 分时点的北京时间，使用 Asia/Shanghai 时区。
    time: datetime
    #: 当前价格。
    price: float | None
    #: 累计成交量。
    volume: float | None
    #: 累计成交额。
    turnover: float | None
    #: 领先指标。
    lead_indicator: float | None


def intraday_data(
    ths_code: str | dict[str, Any],
    date: str | date | datetime | int | None = None,
    *,
    source_timezone: str | None = None,
) -> list[IntradayPoint] | None:
    """查询指定交易日的分时走势，默认查询当天。time 使用北京时间。

    date 沿用行情服务的市场交易日。source_timezone 可指定原始时间所用的 IANA 时区。
    """
    code = _ths_code(ths_code)
    if source_timezone is None:
        lookup_code = code.upper()
        if code.startswith(_US_STOCK_PREFIXES) or lookup_code in _US_INDEX_CODES:
            source_timezone = "America/New_York"
        elif code[:4] in _UK_MARKETS or lookup_code == "UFIIFTSE":
            source_timezone = "Europe/London"
        elif code.startswith("UHK"):
            source_timezone = "Asia/Hong_Kong"
        else:
            source_timezone = _SHANGHAI.key
    zone = ZoneInfo(source_timezone)
    rows = quotes.intraday_bars(ths_code=code, date=_date_text(date))
    if rows is None:
        return None
    return [
        IntradayPoint(
            time=ths_time_to_datetime(row.time, source_timezone=zone),
            price=row.price,
            volume=row.volume,
            turnover=row.turnover,
            lead_indicator=row.lead_indicator,
        )
        for row in rows
    ]


def tick_level1(
    ths_code: str | dict[str, Any],
    count: int | None = 100,
    *,
    start_time: str | date | datetime | None = None,
    end_time: str | date | datetime | None = None,
) -> list[models.Tick] | None:
    """查询普通逐笔成交，可按最近条数或明确时间范围读取。"""
    if count is not None and (start_time is not None or end_time is not None):
        raise ValueError("count 不能与 start_time/end_time 同时使用")
    if (start_time is None) != (end_time is None):
        raise ValueError("start_time 和 end_time 必须同时提供")
    code = _ths_code(ths_code)
    if count is not None:
        if count <= 0:
            raise ValueError("count 必须大于 0")
        rows = quotes.ticks(code, count=int(count))
    elif start_time is not None and end_time is not None:
        rows = quotes.ticks_by_time_range(code, _datetime_text(start_time), _datetime_text(end_time))
    else:
        raise ValueError("请提供 count，或同时提供 start_time 和 end_time")
    if count is not None and rows is not None:
        return rows[-int(count) :]
    return rows


def depth(
    ths_code: str | dict[str, Any] | Sequence[str | dict[str, Any]],
) -> list[models.QuoteOrderBook] | None:
    """查询一只或多只证券的五档盘口。"""
    return quotes.order_books(_ths_codes(ths_code))


def corporate_action(
    ths_code: str | dict[str, Any], count: int = 100,
) -> list[models.CorporateAction] | None:
    """查询最近的分红、送转、配股和除权除息记录。"""
    if count <= 0:
        raise ValueError("count 必须大于 0")
    rows = quotes.corporate_actions(
        ths_code=_ths_code(ths_code),
        start=-int(count),
        end=0,
        adjust=0,
        period=_PERIODS["day"],
    )
    return None if rows is None else rows[-int(count) :]


def search_symbols(pattern: str, market: str | None = None) -> list[models.SecurityCandidate] | None:
    """按代码、拼音或中文名称搜索证券。"""
    pattern = str(pattern).strip()
    if not pattern:
        raise ValueError("pattern 不能为空")
    params: dict[str, Any] = {"pattern": pattern}
    if market:
        params["market"] = _market(market)
    return quotes.search_meta_tickers(**params)


def complete_ths_code(ths_code: str | Sequence[str]) -> list[models.ResolvedSecurity] | None:
    """把一个或多个短代码解析为可用于行情查询的完整证券代码。"""
    if isinstance(ths_code, str):
        codes = [ths_code]
    else:
        codes = list(ths_code)
    codes = [str(code).strip().upper() for code in codes if str(code).strip()]
    if not codes:
        raise ValueError("ths_code 不能为空")
    return quotes.resolve_securities(codes=codes)


def wencai_nlp(
    condition: str,
    markets: str | Iterable[str] | None = None,
    limit: int = 100,
) -> models.WencaiQueryResult | None:
    """执行自然语言选股，返回字段定义、匹配证券和明细行。"""
    condition = str(condition).strip()
    if not condition:
        raise ValueError("condition 不能为空")
    if limit <= 0:
        raise ValueError("limit 必须大于 0")
    return quotes.query_wencai(condition, markets=_markets(markets) or (), limit=int(limit))


def news(*, page: int = 1, page_size: int = 20, tag: str = "") -> models.NewsFlashesResult | None:
    """分页查询 7×24 快讯。"""
    if page <= 0 or page_size <= 0:
        raise ValueError("page 和 page_size 必须大于 0")
    return quotes.news_flashes(
        traversal="page",
        page=int(page),
        page_size=int(page_size),
        tag=str(tag).strip(),
    )


def market_securities(market: str, *, start: int = 0, count: int = 100) -> models.SecuritiesResult | None:
    """按市场查询证券及分页信息。"""
    if start < 0 or count <= 0:
        raise ValueError("start 不能小于 0，count 必须大于 0")
    return quotes.market_securities(
        market=_market(market),
        sort_begin=int(start),
        sort_count=int(count),
    )


def block_constituents(block: int | str, *, start: int = 0, count: int = 100) -> models.SecuritiesResult | None:
    """按板块 ID 或名称查询成分证券及分页信息。"""
    if start < 0 or count <= 0:
        raise ValueError("start 不能小于 0，count 必须大于 0")
    if isinstance(block, int):
        if block <= 0:
            raise ValueError("板块 ID 必须大于 0")
        identity = models.Block(id=block)
    else:
        name = str(block).strip()
        if not name:
            raise ValueError("板块名称不能为空")
        identity = quotes.resolve_block(name)
        if identity is None:
            return None
    return quotes.block_constituents(identity, sort_begin=int(start), sort_count=int(count))


_CONVENIENCE_API = [
    "auth",
    "auth_qrcode",
    "logout",
    "method_inventory",
    "get_price",
    "klines",
    "intraday_data",
    "tick_level1",
    "depth",
    "corporate_action",
    "search_symbols",
    "complete_ths_code",
    "wencai_nlp",
    "news",
    "market_securities",
    "block_constituents",
]


__all__ = _CONVENIENCE_API
