import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.discount_bond_quotes(limit=5)
print(pd.DataFrame(result))
