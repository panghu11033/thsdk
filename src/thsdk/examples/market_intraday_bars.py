import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.market_intraday_bars("UFXBGBPUSD", "0")
print(pd.DataFrame(result))
