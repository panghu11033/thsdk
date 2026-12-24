import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.ice_london_futures_quotes(limit=5)
print(pd.DataFrame(result))
