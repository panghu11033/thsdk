import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.china_us_linkage_quotes(limit=5)
print(pd.DataFrame(result))
