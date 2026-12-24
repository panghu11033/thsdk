import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.cffex_futures_quotes_by_code(["UIFFIC9999"])
print(pd.DataFrame(result))
