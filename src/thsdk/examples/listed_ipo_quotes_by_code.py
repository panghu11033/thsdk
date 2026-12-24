import thsdk
import pandas as pd

thsdk.auth()
listings = thsdk.listed_ipo_quotes(limit=1)
result = thsdk.listed_ipo_quotes_by_code([row.ths_code for row in listings or []])
print(pd.DataFrame(result))
