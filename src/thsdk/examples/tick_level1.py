import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.tick_level1("USHA600519", count=10)
print(pd.DataFrame(result))
