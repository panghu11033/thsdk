import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.us_china_concept_stock_quotes(limit=5)
print(pd.DataFrame(result))
