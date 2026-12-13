"""从 THSDK 生成行业资金快照和热力图，并在 README 缺少引用时补上。"""

from __future__ import annotations

import argparse
import json
import math
from bisect import bisect_right
from contextlib import chdir
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
IMAGE = "![同花顺行业资金热力图](./data/industry_heatmap.svg)"
INDUSTRY_DIRECTORY = 0xCE5F  # 同花顺二级行业，与 industry_constituents.py 一致
RED = ("#643b48", "#913947", "#b63243", "#d6283c")
GREEN = ("#264946", "#17604e", "#087557", "#008458")
NEUTRAL = "#394452"


@dataclass(frozen=True)
class Industry:
    ths_code: str
    name: str
    turnover: float
    main_force_net_inflow: float
    change_percent: float | None

    @property
    def color(self) -> str:
        ratio = self.main_force_net_inflow / self.turnover
        if not ratio:
            return NEUTRAL
        palette = RED if ratio > 0 else GREEN
        return palette[bisect_right((0.01, 0.03, 0.05), abs(ratio))]


def fetch() -> tuple[datetime, list[Industry]]:
    import thsdk

    if not thsdk.auth():
        raise RuntimeError("THSDK 认证失败")
    # 行情接口默认仅返回前 20 项。以当天行业目录确定数量并检查覆盖范围。
    directory = thsdk.list_block_constituents(block=INDUSTRY_DIRECTORY, sort_count=0)
    if not directory or not directory.securities:
        raise RuntimeError("行业目录为空")
    codes = {item.ths_code for item in directory.securities}
    if not all(codes) or (directory.total_count is not None and len(codes) != directory.total_count):
        raise RuntimeError("行业目录不完整")
    quotes = thsdk.industry_block_quotes(limit=len(codes), timeout=30) or []
    if len(quotes) != len(codes) or {q.ths_code for q in quotes} != codes:
        raise RuntimeError("行业行情与行业目录不一致，保留原快照")

    rows = []
    for q in quotes:
        if not q.name or q.turnover is None or q.turnover <= 0 or q.main_force_net_inflow is None:
            raise RuntimeError(f"{q.ths_code} 缺少有效的行业资金数据")
        rows.append(Industry(q.ths_code, q.name, q.turnover, q.main_force_net_inflow, q.change_percent))
    rows.sort(key=lambda row: (-row.turnover, row.ths_code))

    # 板块快照没有时间字段，用成交额最大行业的最新分钟线标记行情时间。
    bars = thsdk.get_price(rows[0].ths_code, frequency="1m", count=1)
    if not bars:
        raise RuntimeError("未获取到行情时间")
    return thsdk.ths_time_to_datetime(bars[-1].time), rows


def treemap(rows: list[Industry], x: float, y: float, width: float, height: float):
    """沿长边按累计成交额二分，保持每个矩形的面积与成交额成比例。"""
    if len(rows) == 1:
        yield rows[0], x, y, width, height
        return
    total = sum(row.turnover for row in rows)
    part = rows[0].turnover
    split = 1
    while split < len(rows) - 1 and part * 2 + rows[split].turnover < total:
        part += rows[split].turnover
        split += 1
    if width >= height:
        cut = width * part / total
        yield from treemap(rows[:split], x, y, cut, height)
        yield from treemap(rows[split:], x + cut, y, width - cut, height)
    else:
        cut = height * part / total
        yield from treemap(rows[:split], x, y, width, cut)
        yield from treemap(rows[split:], x, y + cut, width, height - cut)


def label(x, y, value, size, *, color="#ffffff", anchor="middle", weight=500):
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" fill="{color}">{escape(value)}</text>'
    )


def tile(row: Industry, x, y, width, height) -> str:
    flow = f"{row.main_force_net_inflow / 1e8:+.2f}亿"
    change = f"涨跌 {row.change_percent:+.2f}%" if row.change_percent is not None else ""
    detail = f"{row.name} · 主力净流入 {flow}元 · 成交额 {row.turnover / 1e8:.2f}亿元 {change}"
    parts = [
        f'<g><title>{escape(detail)}</title>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" '
        f'fill="{row.color}" stroke="#10161d" stroke-width="2"/>',
    ]
    # 小格子依次省略涨跌幅、金额、名称，明细保留在 JSON 和 SVG 标题中。
    cx, cy = x + width / 2, y + height / 2
    size = min(26, int((width - 10) / len(row.name)), int(height / 2.6))
    amount_size = min(size, 23, int((width - 8) / (len(flow) * 0.64)))
    if size >= 11:
        show_flow = amount_size >= 11 and height >= size + amount_size + 12
        show_change = show_flow and change and width >= 116 and height >= 99
        baseline = cy + size * 0.34
        if show_flow:
            baseline -= (amount_size + 6) / 2
        if show_change:
            baseline -= 12
        parts.append(label(cx, baseline, row.name, size, weight=600))
        if show_flow:
            baseline += amount_size + 6
            parts.append(label(cx, baseline, flow, amount_size))
        if show_change:
            parts.append(label(cx, baseline + 24, change, 15))
    elif width >= 16:
        columns = int((width - 5) // 11)
        lines = [row.name[i:i + columns] for i in range(0, len(row.name), columns)]
        if len(lines) * 13 + 4 <= height:
            top = cy - len(lines) * 6.5
            for i, line in enumerate(lines):
                parts.append(label(cx, top + i * 13 + 10, line, 11))
    return "".join(parts) + "</g>"


def render(as_of: datetime, rows: list[Industry]) -> str:
    incoming = sum(row.main_force_net_inflow > 0 for row in rows)
    outgoing = sum(row.main_force_net_inflow < 0 for row in rows)
    total = math.fsum(row.main_force_net_inflow for row in rows) / 1e8
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="632" '
        'viewBox="0 0 1120 632" font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">',
        '<title>同花顺行业资金热力图</title>',
        '<rect width="1120" height="632" rx="8" fill="#10161d"/>',
        label(18, 39, "行业资金热力图", 25, anchor="start", weight=700),
        label(234, 38, f"主力净流入  {total:+.2f} 亿元", 18, anchor="start"),
        label(547, 38, f"净流入 {incoming}", 17, color="#ff8590"),
        label(659, 38, f"净流出 {outgoing}", 17, color="#5ed9ab"),
        label(1101, 38, f"行情时间  {as_of:%Y-%m-%d %H:%M}  北京时间", 16,
              color="#c3cbd5", anchor="end"),
    ]
    svg.extend(tile(*cell) for cell in treemap(rows, 14, 60, 1092, 524))
    svg.extend([
        label(18, 613, f"同花顺  ·  {len(rows)} 个行业     面积代表成交额，颜色代表主力净流入占成交额比例",
              16, color="#c3cbd5", anchor="start"),
        label(760, 613, "净流出", 16, anchor="end"),
        label(1053, 613, "净流入", 16, anchor="start"),
    ])
    for i, color in enumerate((*reversed(GREEN), NEUTRAL, *RED)):
        svg.append(f'<rect x="{772 + 30*i}" y="600" width="28" height="14" fill="{color}"/>')
    return "\n".join(svg) + "\n</svg>\n"


def generate_heatmap() -> None:
    # THSDK 在工作目录保存 account.session，避免写入仓库。
    with TemporaryDirectory() as workdir, chdir(workdir):
        as_of, rows = fetch()
    snapshot = {"as_of": as_of.isoformat(), "industries": [asdict(row) for row in rows]}
    data = json.dumps(snapshot, ensure_ascii=False, allow_nan=False, indent=2)
    svg = render(as_of, rows)
    output = ROOT / "data"
    output.mkdir(exist_ok=True)
    (output / "industry_flow.json").write_text(data + "\n", encoding="utf-8")
    (output / "industry_heatmap.svg").write_text(svg, encoding="utf-8")
    print(f"{as_of.isoformat()} 共 {len(rows)} 个行业")


def update_readme() -> None:
    if not (ROOT / "data/industry_heatmap.svg").is_file():
        return
    path = ROOT / "README.md"
    content = path.read_text(encoding="utf-8")
    if IMAGE in content:
        return
    title, _, body = content.partition("\n")
    if title.startswith("# "):
        content = title + "\n\n" + IMAGE + "\n\n" + body.lstrip("\n")
    else:
        content = IMAGE + "\n\n" + content
    path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme-only", action="store_true", help="只检查 README，不请求行情")
    if not parser.parse_args().readme_only:
        generate_heatmap()
    update_readme()

