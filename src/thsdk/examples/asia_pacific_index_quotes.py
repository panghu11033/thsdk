import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.asia_pacific_index_quotes(limit=5)
print(pd.DataFrame(result))
