import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.london_gdr_quotes(limit=5)
print(pd.DataFrame(result))
