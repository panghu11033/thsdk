import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.main_futures_contract_quotes(limit=5)
print(pd.DataFrame(result))
