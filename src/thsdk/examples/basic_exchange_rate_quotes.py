import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.basic_exchange_rate_quotes(limit=5)
print(pd.DataFrame(result))
