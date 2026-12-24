import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.all_index_quotes(limit=5)
print(pd.DataFrame(result))
