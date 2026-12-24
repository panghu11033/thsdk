import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.well_known_us_stock_quotes(limit=5)
print(pd.DataFrame(result))
