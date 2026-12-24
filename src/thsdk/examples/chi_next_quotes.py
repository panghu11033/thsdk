import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.chi_next_quotes(limit=5)
print(pd.DataFrame(result))
