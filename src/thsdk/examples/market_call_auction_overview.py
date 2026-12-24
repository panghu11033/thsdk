from datetime import date

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.market_call_auction_overview("USHI1A0001", date(2026, 12, 9))
print(pd.DataFrame(result.points if result is not None else None))
