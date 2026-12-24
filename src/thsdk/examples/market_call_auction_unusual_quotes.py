import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.market_call_auction_unusual_quotes(limit=5)
print(pd.DataFrame(result))
