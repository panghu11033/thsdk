import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.reverse_exchange_rate_quotes(limit=5)
print(pd.DataFrame(result))
