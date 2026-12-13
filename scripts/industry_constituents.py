"""使用 THSDK 导出同花顺二级行业及其成分股。"""

from __future__ import annotations

import argparse
import csv
import time
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory

import thsdk
from thsdk.models import SecuritiesResult, SecurityItem


ROOT = Path(__file__).resolve().parents[1]
INDUSTRY_DIRECTORY = 0xCE5F
DEFAULT_OUTPUT = ROOT / "data" / "industry_constituents.csv"
CSV_COLUMNS = ("行业代码", "行业名称", "成分股数量", "成分股")


def full_code(item: SecurityItem) -> str:
    """取得用于导出的完整证券代码。"""

    return (item.full_code or item.ths_code or "").strip()


def checked_securities(result: SecuritiesResult | None, label: str) -> list[SecurityItem]:
    """检查查询结果是否完整，服务端未提供总数时跳过数量校验。"""

    if result is None:
        raise RuntimeError(f"{label}查询未返回结果")
    items = result.securities or []
    total = result.total_count
    if total is not None and total >= 0 and len(items) != total:
        raise RuntimeError(f"{label}应有 {total} 条，本次返回 {len(items)} 条")
    if not items:
        raise RuntimeError(f"{label}为空")
    codes = {full_code(item) for item in items}
    if "" in codes:
        raise RuntimeError(f"{label}中存在缺少证券代码的记录")
    if len(codes) != len(items):
        raise RuntimeError(f"{label}中存在重复的证券代码")
    return items


def constituent_code_sort_key(value: str) -> tuple[str, str]:
    """按短代码排序，完整代码的四字符市场前缀用于消除同码歧义。"""

    if len(value) > 4:
        return value[4:], value[:4]
    return value, ""


def load_industries(limit: int | None = None) -> list[SecurityItem]:
    """取得同花顺二级行业目录。"""

    result = thsdk.list_block_constituents(
        block=INDUSTRY_DIRECTORY,
        sort_begin=0,
        sort_count=0,
        sort_id="55",
        sort_order="A",
    )
    industries = checked_securities(result, "行业目录")
    return industries[:limit]


def load_constituents(industry: SecurityItem) -> list[SecurityItem]:
    """按行业证券身份取得该行业的全部关联成分股。"""

    result = thsdk.related_securities(
        ths_code=industry.ths_code or full_code(industry),
        sort_begin=0,
        sort_count=0,
        sort_id="55",
        sort_order="A",
    )
    return checked_securities(result, "成分股")


def fetch(
    delay: float, limit: int | None,
) -> tuple[list[dict[str, str | int]], list[str]]:
    """查询行业成分，汇总各行业的失败信息。"""

    print("正在认证……")
    if not thsdk.auth():
        raise RuntimeError("THSDK 认证失败")

    industries = load_industries(limit)
    print(f"找到 {len(industries)} 个行业。")

    summaries: list[dict[str, str | int]] = []
    failures: list[str] = []

    for index, industry in enumerate(industries, start=1):
        industry_code = full_code(industry)
        industry_name = industry.name.strip()
        label = f"{industry_name} ({industry_code})"

        try:
            members = load_constituents(industry)
            member_codes = sorted(
                (full_code(item) for item in members),
                key=constituent_code_sort_key,
            )
            summaries.append(
                {
                    "行业代码": industry_code,
                    "行业名称": industry_name,
                    "成分股数量": len(member_codes),
                    "成分股": ",".join(member_codes),
                }
            )
            print(f"[{index}/{len(industries)}] {label}: {len(member_codes)} 只")
        except Exception as exc:  # 继续检查其余行业，最后统一报告
            message = f"{label}: {exc}"
            failures.append(message)
            print(f"[{index}/{len(industries)}] {label}: 获取失败 - {exc}")

        if delay > 0 and index < len(industries):
            time.sleep(delay)

    return summaries, failures


def export_industry_constituents(
    output: Path,
    *,
    delay: float = 0.5,
    limit: int | None = None,
) -> tuple[list[dict[str, str | int]], list[str]]:
    """仅在所有请求的行业都查询成功后替换 CSV。"""

    # THSDK 在工作目录保存 account.session，避免写入仓库。
    with TemporaryDirectory() as workdir, chdir(workdir):
        summaries, failures = fetch(delay, limit)
    if failures or not summaries:
        return summaries, failures

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as staging:
        pending = Path(staging) / output.name
        with pending.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=CSV_COLUMNS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(summaries)
        pending.replace(output)
    return summaries, failures


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"CSV 输出路径（默认：{DEFAULT_OUTPUT}）",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.5,
        help="每个行业之间的等待秒数（默认：0.5）",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="只处理前 N 个行业，适合快速试跑",
    )
    args = parser.parse_args()
    if args.delay < 0:
        parser.error("--delay 不能小于 0")
    if args.limit is not None and args.limit <= 0:
        parser.error("--limit 必须大于 0")
    return args


def main() -> int:
    args = parse_args()
    result, failures = export_industry_constituents(
        args.output,
        delay=args.delay,
        limit=args.limit,
    )

    if failures:
        print(f"\n有 {len(failures)} 个行业获取失败，未更新 CSV：")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"\n已保存 {len(result)} 个行业到：{args.output.resolve()}")
    print("\n结果预览：")
    print(*CSV_COLUMNS[:3], sep="\t")
    for row in result[:5]:
        print(*(row[key] for key in CSV_COLUMNS[:3]), sep="\t")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


