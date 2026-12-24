import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.earnings_growth_forecast_quotes(limit=5)
print(pd.DataFrame(result))
