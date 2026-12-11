"""查询个股分时走势，time 为带 Asia/Shanghai 时区的 datetime。"""

import thsdk

thsdk.auth()
result = thsdk.intraday_data("USHA600519")
thsdk.print((result or [])[-5:])
