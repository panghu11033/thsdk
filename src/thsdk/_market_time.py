from __future__ import annotations

from datetime import datetime, tzinfo
from operator import index
from typing import SupportsIndex
from zoneinfo import ZoneInfo


_SHANGHAI = ZoneInfo("Asia/Shanghai")


def ths_time_to_datetime(
    value: SupportsIndex,
    *,
    source_timezone: str | tzinfo = _SHANGHAI,
) -> datetime:
    """将同花顺紧凑分钟时间转换成带 Asia/Shanghai 时区的 datetime。

    source_timezone 表示编码所用的市场时区，可传 IANA 时区名或 tzinfo。
    默认按北京时间解读。无效的编码会引发 ValueError。
    """
    if isinstance(value, bool):
        raise TypeError("THS 时间必须是整数")
    encoded = index(value)
    if not 0 <= encoded < (1 << 28):
        raise ValueError(f"无效的 THS 时间编码: {encoded}")

    year = 1900 + ((encoded >> 20) & 0xFF)
    month = (encoded >> 16) & 0x0F
    day = (encoded >> 11) & 0x1F
    hour = (encoded >> 6) & 0x1F
    minute = encoded & 0x3F
    zone = ZoneInfo(source_timezone) if isinstance(source_timezone, str) else source_timezone
    if not isinstance(zone, tzinfo):
        raise TypeError("source_timezone 必须是 IANA 时区名或 tzinfo")
    try:
        market_time = datetime(year, month, day, hour, minute, tzinfo=zone)
    except ValueError as exc:
        raise ValueError(f"无效的 THS 时间编码: {encoded}") from exc
    if market_time.utcoffset() is None:
        raise ValueError("source_timezone 必须为该时间提供 UTC 偏移")
    return market_time.astimezone(_SHANGHAI)
