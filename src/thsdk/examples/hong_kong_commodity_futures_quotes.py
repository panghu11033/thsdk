import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.hong_kong_commodity_futures_quotes(limit=5)
print(pd.DataFrame(result))
