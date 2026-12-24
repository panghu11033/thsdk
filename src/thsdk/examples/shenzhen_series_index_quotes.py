import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.shenzhen_series_index_quotes(limit=5)
print(pd.DataFrame(result))
