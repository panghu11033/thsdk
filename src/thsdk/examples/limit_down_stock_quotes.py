import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.limit_down_stock_quotes(limit=5)
print(pd.DataFrame(result))
