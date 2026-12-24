import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.hong_kong_interest_rate_futures_quotes(limit=5)
print(pd.DataFrame(result))
