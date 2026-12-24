import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.domestic_futures_quotes_by_code(["UCFSzn9999"])
print(pd.DataFrame(result))
