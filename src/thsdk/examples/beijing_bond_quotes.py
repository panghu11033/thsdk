import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.beijing_bond_quotes(limit=5)
print(pd.DataFrame(result))
