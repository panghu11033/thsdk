import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.europe_africa_middle_east_index_quotes(limit=5)
print(pd.DataFrame(result))
