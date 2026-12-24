import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.futures_stock_linkage_quotes_by_code(["UCFSfu9999"])
print(pd.DataFrame(result))
