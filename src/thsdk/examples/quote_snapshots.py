import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.quote_snapshots(["USHA600519", "USZA000001"])
print(pd.DataFrame(result))
