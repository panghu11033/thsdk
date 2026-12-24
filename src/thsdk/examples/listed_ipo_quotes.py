import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.listed_ipo_quotes(limit=5)
print(pd.DataFrame(result))
