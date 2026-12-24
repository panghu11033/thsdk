import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.star_market_quotes(limit=5)
print(pd.DataFrame(result))
