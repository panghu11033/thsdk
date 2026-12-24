import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.shenzhen_a_share_quotes(limit=5)
print(pd.DataFrame(result))
