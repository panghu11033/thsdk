import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.index_quotes_by_code(["USHI1B0001"])
print(pd.DataFrame(result))
