import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.local_government_bond_quotes(limit=5)
print(pd.DataFrame(result))
