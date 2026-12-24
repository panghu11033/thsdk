import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.ice_new_york_futures_quotes(limit=5)
print(pd.DataFrame(result))
