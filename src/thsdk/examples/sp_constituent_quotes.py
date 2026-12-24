import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.sp_constituent_quotes(limit=5)
print(pd.DataFrame(result))
