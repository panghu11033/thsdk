import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_intraday_bars(
    security="USHA600519",
    date="0",
)
print(pd.DataFrame(result))
