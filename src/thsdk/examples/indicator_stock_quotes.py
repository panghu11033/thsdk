import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.indicator_stock_quotes(limit=5)
print(pd.DataFrame(result))
