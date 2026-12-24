import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.global_index_quotes_by_code(["UFIINYA"])
print(pd.DataFrame(result))
