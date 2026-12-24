"""查询个股分时走势，time 为带 Asia/Shanghai 时区的 datetime。"""

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.intraday_data("USHA600519")
print(pd.DataFrame((result or [])[-5:]))
