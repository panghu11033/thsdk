import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.fund_realtime_snapshots("etf", ["USHJ510050"])
print(pd.DataFrame(result.funds if result is not None else None))
