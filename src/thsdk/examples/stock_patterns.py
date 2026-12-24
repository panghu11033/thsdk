import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.stock_patterns()
print(pd.DataFrame(result))
