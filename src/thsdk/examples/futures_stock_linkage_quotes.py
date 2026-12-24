import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.futures_stock_linkage_quotes(limit=5)
print(pd.DataFrame(result))
