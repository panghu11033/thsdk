import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.bmd_futures_quotes(limit=5)
print(pd.DataFrame(result))
