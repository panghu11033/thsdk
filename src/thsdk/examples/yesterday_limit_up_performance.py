from datetime import date

import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.yesterday_limit_up_performance(date(2026, 12, 9))
print(pd.DataFrame(result))
