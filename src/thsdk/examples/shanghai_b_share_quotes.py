import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.shanghai_b_share_quotes(limit=5)
print(pd.DataFrame(result))
