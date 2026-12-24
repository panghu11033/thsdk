import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.fund_heavy_holding_stock_quotes(limit=5)
print(pd.DataFrame(result))
