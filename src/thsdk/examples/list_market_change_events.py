import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_market_change_events()
print(pd.DataFrame(result))
