import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.treasury_bond_quotes(limit=5)
print(pd.DataFrame(result))
