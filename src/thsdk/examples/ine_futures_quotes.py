import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.ine_futures_quotes(limit=5)
print(pd.DataFrame(result))
