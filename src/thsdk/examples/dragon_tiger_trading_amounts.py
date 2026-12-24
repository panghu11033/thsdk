import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.dragon_tiger_trading_amounts(-5, 0)
print(pd.DataFrame(result))
