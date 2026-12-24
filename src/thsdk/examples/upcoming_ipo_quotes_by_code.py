import thsdk
import pandas as pd

thsdk.auth()
listings = thsdk.upcoming_ipo_quotes(limit=1)
result = thsdk.upcoming_ipo_quotes_by_code([row.ths_code for row in listings or []])
print(pd.DataFrame(result))
