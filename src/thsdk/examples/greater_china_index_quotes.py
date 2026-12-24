import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.greater_china_index_quotes(limit=5)
print(pd.DataFrame(result))
