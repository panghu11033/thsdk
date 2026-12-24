import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.upcoming_ipo_quotes(limit=5)
print(pd.DataFrame(result))
