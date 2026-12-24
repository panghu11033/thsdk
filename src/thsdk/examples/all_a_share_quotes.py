import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.all_a_share_quotes(limit=5)
print(pd.DataFrame(result))
