import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.limit_down_break_stock_quotes(limit=5)
print(pd.DataFrame(result))
