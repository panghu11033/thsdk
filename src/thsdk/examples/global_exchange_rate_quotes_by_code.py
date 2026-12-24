import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.global_exchange_rate_quotes_by_code(["UFXBEURUSD"])
print(pd.DataFrame(result))
