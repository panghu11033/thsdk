import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.dce_futures_quotes(limit=5)
print(pd.DataFrame(result))
