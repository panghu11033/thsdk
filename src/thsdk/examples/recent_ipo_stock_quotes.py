import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.recent_ipo_stock_quotes(limit=5)
print(pd.DataFrame(result))
