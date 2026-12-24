import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.important_index_quotes(limit=5)
print(pd.DataFrame(result))
