from datetime import date

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.opening_call_auction_quotes("USHA600519", date(2026, 12, 9))
print(pd.DataFrame(result))
