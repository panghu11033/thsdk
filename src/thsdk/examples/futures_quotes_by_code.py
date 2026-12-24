import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.futures_quotes_by_code(["UCMN@RB27Z"])
print(pd.DataFrame(result))
