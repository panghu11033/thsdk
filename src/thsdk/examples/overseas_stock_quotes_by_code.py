import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.overseas_stock_quotes_by_code(["UNQSAAPL"])
print(pd.DataFrame(result))
