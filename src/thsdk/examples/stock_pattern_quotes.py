import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.stock_pattern_quotes(21, limit=5)
print(pd.DataFrame(result))
