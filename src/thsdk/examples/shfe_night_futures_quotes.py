import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.shfe_night_futures_quotes(limit=5)
print(pd.DataFrame(result))
