import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.china_us_linkage_quotes_by_code(["UNQSAAPL"])
print(pd.DataFrame(result))
