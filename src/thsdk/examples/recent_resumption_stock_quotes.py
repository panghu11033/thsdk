import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.recent_resumption_stock_quotes(limit=5)
print(pd.DataFrame(result))
