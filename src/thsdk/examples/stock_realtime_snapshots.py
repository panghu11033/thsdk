import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.stock_realtime_snapshots(["USHA600519"])
print(pd.DataFrame(result.stocks if result is not None else None))
