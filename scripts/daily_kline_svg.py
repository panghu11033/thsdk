"""获取 USZA300033 近 100 个交易日的前复权日 K 线并生成 SVG。"""

from __future__ import annotations

import argparse
import json
import math
import os
import tempfile
from contextlib import chdir
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
SYMBOL = "USZA300033"
BAR_COUNT = 100
DEFAULT_SVG = ROOT / "data" / "usza300033_daily_kline.svg"
DEFAULT_JSON = ROOT / "data" / "usza300033_daily_kline.json"
README_IMAGE = "![USZA300033 近100个交易日日K线](./data/usza300033_daily_kline.svg)"

WIDTH = 1200
HEIGHT = 720
LEFT = 86
RIGHT = 1172
PRICE_TOP = 108
PRICE_BOTTOM = 500
VOLUME_TOP = 548
VOLUME_BOTTOM = 642

UP = "#f05268"
DOWN = "#21b889"
FLAT = "#94a3b8"
GRID = "#2b3440"
TEXT = "#c8d0da"
MUTED = "#8491a0"
BACKGROUND = "#10161d"


@dataclass(frozen=True, slots=True)
class Bar:
    date: str
    open: float
    high: float
    low: float
    close: float
    volume: float

    @property
    def color(self) -> str:
        if self.close > self.open:
            return UP
        if self.close < self.open:
            return DOWN
        return FLAT


def bar_from_record(record: object) -> Bar:
    """转换并校验 THSDK K 线记录。"""

    raw_date = str(getattr(record, "time", "")).strip()
    if len(raw_date) != 8 or not raw_date.isdigit():
        raise RuntimeError(f"日 K 日期格式无效: {raw_date!r}")
    try:
        date = datetime.strptime(raw_date, "%Y%m%d").date().isoformat()
    except ValueError as exc:
        raise RuntimeError(f"日 K 日期无效: {raw_date!r}") from exc

    values: dict[str, float] = {}
    for field in ("open", "high", "low", "close"):
        value = getattr(record, field, None)
        if value is None:
            raise RuntimeError(f"{date} 日 K 缺少 {field} 价格")
        number = float(value)
        if not math.isfinite(number):
            raise RuntimeError(f"{date} 日 K 的 {field} 价格无效")
        values[field] = number

    volume_value = getattr(record, "volume", None)
    volume = 0.0 if volume_value is None else float(volume_value)
    if not math.isfinite(volume) or volume < 0:
        raise RuntimeError(f"{date} 日 K 的成交量无效")

    tolerance = max(abs(values["high"]), abs(values["low"]), 1.0) * 1e-9
    if values["high"] + tolerance < max(values["open"], values["close"]):
        raise RuntimeError(f"{date} 日 K 最高价低于开盘价或收盘价")
    if values["low"] - tolerance > min(values["open"], values["close"]):
        raise RuntimeError(f"{date} 日 K 最低价高于开盘价或收盘价")
    if values["high"] + tolerance < values["low"]:
        raise RuntimeError(f"{date} 日 K 最高价低于最低价")

    return Bar(date=date, volume=volume, **values)


def fetch_bars() -> list[Bar]:
    """认证并获取最近 100 根日 K。"""

    import thsdk

    if not thsdk.auth():
        raise RuntimeError("THSDK 认证失败")

    records = thsdk.get_price(SYMBOL, frequency="daily", count=BAR_COUNT, fq="pre")
    if not records or len(records) < BAR_COUNT:
        actual = 0 if not records else len(records)
        raise RuntimeError(f"{SYMBOL} 日 K 不足 {BAR_COUNT} 根，本次返回 {actual} 根")

    bars = sorted((bar_from_record(record) for record in records), key=lambda bar: bar.date)
    bars = bars[-BAR_COUNT:]
    dates = [bar.date for bar in bars]
    if len(set(dates)) != len(dates):
        raise RuntimeError(f"{SYMBOL} 日 K 包含重复交易日期")
    if len(bars) != BAR_COUNT:
        raise RuntimeError(f"{SYMBOL} 日 K 处理后不足 {BAR_COUNT} 根")
    return bars


def nice_step(span: float, target_ticks: int = 5) -> float:
    """取易读的价格轴刻度间隔。"""

    raw = span / target_ticks
    if raw <= 0 or not math.isfinite(raw):
        return 1.0
    power = 10 ** math.floor(math.log10(raw))
    fraction = raw / power
    multiplier = next((value for value in (1, 2, 2.5, 5, 10) if fraction <= value), 10)
    return multiplier * power


def price_axis(bars: list[Bar]) -> tuple[float, float, list[float]]:
    lowest = min(bar.low for bar in bars)
    highest = max(bar.high for bar in bars)
    span = highest - lowest
    if span <= 0:
        span = max(abs(highest) * 0.02, 0.01)
    padding = span * 0.045
    step = nice_step(span + padding * 2)
    axis_min = math.floor((lowest - padding) / step) * step
    axis_max = math.ceil((highest + padding) / step) * step
    if axis_max <= axis_min:
        axis_max = axis_min + step
    ticks = []
    value = axis_min
    while value <= axis_max + step * 1e-8 and len(ticks) < 20:
        ticks.append(0.0 if abs(value) < step * 1e-10 else value)
        value += step
    return axis_min, axis_max, ticks


def text(x: float, y: float, value: str, size: int, *, color: str = TEXT,
         anchor: str = "start", weight: int = 400) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" fill="{color}">{escape(value)}</text>'
    )


def format_price(value: float) -> str:
    return f"{value:,.2f}"


def moving_average(bars: list[Bar], period: int) -> list[float | None]:
    result: list[float | None] = [None] * len(bars)
    running = 0.0
    for index, bar in enumerate(bars):
        running += bar.close
        if index >= period:
            running -= bars[index - period].close
        if index >= period - 1:
            result[index] = running / period
    return result


def render_svg(bars: list[Bar]) -> str:
    """渲染价格蜡烛、成交量和 MA5/MA20。"""

    if not bars:
        raise ValueError("至少需要一根 K 线")

    axis_min, axis_max, ticks = price_axis(bars)
    plot_width = RIGHT - LEFT
    plot_height = PRICE_BOTTOM - PRICE_TOP
    step_x = plot_width / len(bars)
    candle_width = min(7.0, step_x * 0.64)

    def y_price(value: float) -> float:
        return PRICE_BOTTOM - (value - axis_min) / (axis_max - axis_min) * plot_height

    max_volume = max((bar.volume for bar in bars), default=0.0)
    if max_volume <= 0:
        max_volume = 1.0

    latest = bars[-1]
    previous = bars[-2].close if len(bars) > 1 else latest.open
    change = latest.close - previous
    change_pct = change / previous * 100 if previous else 0.0
    change_color = UP if change > 0 else DOWN if change < 0 else FLAT

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="chart-title chart-desc" '
        'font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">',
        '<title id="chart-title">USZA300033 近100个交易日日K线</title>',
        '<desc id="chart-desc">前复权日线蜡烛图，包含成交量、五日均线和二十日均线。</desc>',
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="12" fill="{BACKGROUND}"/>',
        text(30, 44, "同花顺 · USZA300033", 25, color="#f2f5f8", weight=700),
        text(31, 72, f"近 {len(bars)} 个交易日日 K 线 · 前复权 · 截至 {latest.date}", 15, color=MUTED),
        text(RIGHT, 42, f"收盘 {format_price(latest.close)}", 19, color=change_color,
             anchor="end", weight=700),
        text(RIGHT, 70, f"日涨跌 {change:+.2f} ({change_pct:+.2f}%)", 14,
             color=change_color, anchor="end"),
    ]

    # 价格水平网格和左侧刻度。
    for tick in ticks:
        y = y_price(tick)
        svg.append(f'<line x1="{LEFT}" y1="{y:.1f}" x2="{RIGHT}" y2="{y:.1f}" '
                   f'stroke="{GRID}" stroke-width="1"/>')
        svg.append(text(LEFT - 12, y + 4, format_price(tick), 12, color=MUTED, anchor="end"))

    # 成交量参考线和标签。
    svg.extend([
        f'<line x1="{LEFT}" y1="{VOLUME_TOP}" x2="{RIGHT}" y2="{VOLUME_TOP}" '
        f'stroke="{GRID}" stroke-width="1"/>',
        text(LEFT, VOLUME_TOP - 9, "成交量", 12, color=MUTED),
    ])

    for index, bar in enumerate(bars):
        x = LEFT + (index + 0.5) * step_x
        y_high = y_price(bar.high)
        y_low = y_price(bar.low)
        y_open = y_price(bar.open)
        y_close = y_price(bar.close)
        body_top = min(y_open, y_close)
        body_height = max(abs(y_close - y_open), 1.2)
        svg.append(f'<g><title>{escape(bar.date)} 开 {format_price(bar.open)} · '
                   f'高 {format_price(bar.high)} · 低 {format_price(bar.low)} · '
                   f'收 {format_price(bar.close)} · 量 {bar.volume:g}</title>')
        svg.append(f'<line x1="{x:.2f}" y1="{y_high:.2f}" x2="{x:.2f}" y2="{y_low:.2f}" '
                   f'stroke="{bar.color}" stroke-width="1.3"/>')
        svg.append(f'<rect x="{x - candle_width / 2:.2f}" y="{body_top:.2f}" '
                   f'width="{candle_width:.2f}" height="{body_height:.2f}" '
                   f'fill="{bar.color}"/>')
        volume_height = bar.volume / max_volume * (VOLUME_BOTTOM - VOLUME_TOP - 5)
        svg.append(f'<rect x="{x - candle_width / 2:.2f}" '
                   f'y="{VOLUME_BOTTOM - volume_height:.2f}" width="{candle_width:.2f}" '
                   f'height="{volume_height:.2f}" fill="{bar.color}" opacity="0.72"/>')
        svg.append("</g>")

    # 均线绘制在蜡烛上方，前置不足周期的数据不连线。
    for period, color in ((5, "#f5c451"), (20, "#65a9ff")):
        average = moving_average(bars, period)
        points = [
            f"{LEFT + (index + 0.5) * step_x:.2f},{y_price(value):.2f}"
            for index, value in enumerate(average) if value is not None
        ]
        if len(points) > 1:
            svg.append(f'<polyline points="{" ".join(points)}" fill="none" '
                       f'stroke="{color}" stroke-width="1.7" stroke-linejoin="round" '
                       'stroke-linecap="round" opacity="0.95"/>')

    # 十个日期刻度，保持标签间距稳定。
    tick_count = min(10, len(bars))
    indices = sorted({round(i * (len(bars) - 1) / max(tick_count - 1, 1))
                      for i in range(tick_count)})
    for index in indices:
        x = LEFT + (index + 0.5) * step_x
        svg.append(f'<line x1="{x:.1f}" y1="{VOLUME_BOTTOM}" x2="{x:.1f}" y2="{VOLUME_BOTTOM + 4}" '
                   f'stroke="{MUTED}" stroke-width="1"/>')
        svg.append(text(x, VOLUME_BOTTOM + 23, bars[index].date[5:], 12, color=MUTED,
                        anchor="middle"))

    # 图例和数据口径。
    legend_y = 694
    svg.extend([
        f'<rect x="{LEFT}" y="{legend_y - 12}" width="10" height="10" rx="2" fill="{UP}"/>',
        text(LEFT + 16, legend_y - 3, "上涨", 12, color=TEXT),
        f'<rect x="{LEFT + 62}" y="{legend_y - 12}" width="10" height="10" rx="2" fill="{DOWN}"/>',
        text(LEFT + 78, legend_y - 3, "下跌", 12, color=TEXT),
        f'<line x1="{LEFT + 137}" y1="{legend_y - 7}" x2="{LEFT + 157}" y2="{legend_y - 7}" '
        'stroke="#f5c451" stroke-width="2"/>',
        text(LEFT + 164, legend_y - 3, "MA5", 12, color=TEXT),
        f'<line x1="{LEFT + 218}" y1="{legend_y - 7}" x2="{LEFT + 238}" y2="{legend_y - 7}" '
        'stroke="#65a9ff" stroke-width="2"/>',
        text(LEFT + 245, legend_y - 3, "MA20", 12, color=TEXT),
        text(RIGHT, legend_y - 3, "数据来源 THSDK · 日线前复权", 12, color=MUTED, anchor="end"),
        "</svg>",
    ])
    return "\n".join(svg) + "\n"


def write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_name: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=path.parent,
            prefix=f".{path.name}.", suffix=".tmp", delete=False,
        ) as stream:
            temporary_name = stream.name
            stream.write(content)
        os.chmod(temporary_name, 0o644)
        os.replace(temporary_name, path)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)


def generate(svg_path: Path = DEFAULT_SVG, json_path: Path = DEFAULT_JSON) -> list[Bar]:
    # THSDK 会在当前工作目录保存可复用会话，避免污染仓库。
    with tempfile.TemporaryDirectory(prefix="thsdk-daily-kline-") as workdir, chdir(workdir):
        bars = fetch_bars()

    snapshot = {
        "symbol": SYMBOL,
        "frequency": "daily",
        "adjustment": "pre",
        "count": len(bars),
        "as_of": bars[-1].date,
        "bars": [asdict(bar) for bar in bars],
    }
    write_atomic(json_path, json.dumps(snapshot, ensure_ascii=False, allow_nan=False, indent=2) + "\n")
    write_atomic(svg_path, render_svg(bars))
    print(f"已生成 {SYMBOL} {len(bars)} 根日 K，最新日期 {bars[-1].date}")
    print(f"SVG: {svg_path}")
    print(f"JSON: {json_path}")
    return bars


def update_readme(svg_path: Path = DEFAULT_SVG) -> None:
    """仅在 SVG 已生成且 README 尚无图表引用时补上引用。"""

    if svg_path.resolve() != DEFAULT_SVG.resolve():
        return
    if not svg_path.is_file():
        return
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    if README_IMAGE in content:
        return
    title, separator, body = content.partition("\n")
    if separator and title.startswith("# "):
        updated = title + "\n\n" + README_IMAGE + "\n\n" + body.lstrip("\n")
    else:
        updated = README_IMAGE + "\n\n" + content
    readme.write_text(updated, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--svg", type=Path, default=DEFAULT_SVG, help="SVG 输出路径")
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON, help="OHLC JSON 输出路径")
    parser.add_argument("--readme-only", action="store_true", help="仅补充已生成 SVG 的 README 引用")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.readme_only:
        generate(args.svg, args.json)
    update_readme(args.svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

