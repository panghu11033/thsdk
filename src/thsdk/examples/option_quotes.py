import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.option_quotes("USHJ510050", limit=5)
print(pd.DataFrame(result))
