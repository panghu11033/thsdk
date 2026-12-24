import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.klines("USHA600519", count=10)
print(pd.DataFrame(result))
