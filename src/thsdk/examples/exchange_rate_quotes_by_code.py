import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.exchange_rate_quotes_by_code(["UFXBGBPUSD"])
print(pd.DataFrame(result))
