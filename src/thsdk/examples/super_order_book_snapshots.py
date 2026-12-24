"""查询单只证券在指定时间段内的历史超级盘口。"""

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.super_order_book_snapshots(
    "USHA600519",
    "2026-12-09T09:30:00+08:00",
    "2026-12-09T09:35:00+08:00",
)
print(pd.DataFrame(result))
