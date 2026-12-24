import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.ticks_by_time_range(
    "USHA600519",
    "2026-12-09T09:30:00+08:00",
    "2026-12-09T09:35:00+08:00",
)
print(pd.DataFrame(result))
