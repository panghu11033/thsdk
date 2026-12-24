import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.b_share_quotes_by_code(["USHB900901"])
print(pd.DataFrame(result))
