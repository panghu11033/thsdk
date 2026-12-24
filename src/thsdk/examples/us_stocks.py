import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.us_stocks(sort_count=5)
print(pd.DataFrame(result.stocks if result is not None else None))
