from datetime import date

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.dragon_tiger_active_trader_quotes(date(2026, 12, 9), limit=5)
print(pd.DataFrame(result))
