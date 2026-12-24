import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.a_share_quotes_by_code(["USHA600519"])
print(pd.DataFrame(result))
