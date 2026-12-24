import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.bond_repo_quotes(limit=5)
print(pd.DataFrame(result))
