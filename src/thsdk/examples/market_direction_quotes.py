import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.market_direction_quotes(limit=5)
print(pd.DataFrame(result))
