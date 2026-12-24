import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.hong_kong_stock_quotes_by_code(["UHKMHK0700"])
print(pd.DataFrame(result))
