import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.dow_jones_constituent_quotes(limit=5)
print(pd.DataFrame(result))
