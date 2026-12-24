"""查询 A 股历史交易日历，适合对齐多个个股或指数最近 N 个实际交易日。"""

from datetime import date

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.calendar(date(2026, 12, 1), date(2026, 12, 9))
print(pd.DataFrame(result.dates if result is not None else None, columns=["date"]))
