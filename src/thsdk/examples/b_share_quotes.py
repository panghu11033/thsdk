import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.b_share_quotes(limit=5)
print(pd.DataFrame(result))
