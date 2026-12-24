import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.exchange_rates("UFXB", sort_count=5)
print(pd.DataFrame(result.rates if result is not None else None))
