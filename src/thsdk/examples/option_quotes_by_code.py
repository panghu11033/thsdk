import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.option_quotes_by_code(["USOO09HGPI"])
print(pd.DataFrame(result))
