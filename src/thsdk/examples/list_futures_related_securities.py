import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_futures_related_securities()
print(pd.DataFrame(result))
