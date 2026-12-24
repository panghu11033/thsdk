import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.well_known_uk_stock_quotes(limit=5)
print(pd.DataFrame(result))
