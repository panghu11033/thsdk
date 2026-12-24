import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.t0_fund_quotes(limit=5)
print(pd.DataFrame(result))
