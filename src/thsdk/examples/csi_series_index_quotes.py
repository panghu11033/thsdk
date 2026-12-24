import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.csi_series_index_quotes(limit=5)
print(pd.DataFrame(result))
