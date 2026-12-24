import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.market_realtime_quotes(["UNQSAAPL"])
print(pd.DataFrame(result))
