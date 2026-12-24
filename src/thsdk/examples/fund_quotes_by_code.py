import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.fund_quotes_by_code(["USHJ510050"])
print(pd.DataFrame(result))
