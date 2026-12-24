import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.beijing_a_share_quotes(limit=5)
print(pd.DataFrame(result))
