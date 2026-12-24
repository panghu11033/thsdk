import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.depth(["USHA600519", "USZA300033"])
print(pd.DataFrame(result))
