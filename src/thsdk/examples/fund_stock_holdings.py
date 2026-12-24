import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.fund_stock_holdings("110011")
print(pd.DataFrame(result))
