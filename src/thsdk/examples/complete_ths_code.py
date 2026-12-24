import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.complete_ths_code(["300033", "600519"])
print(pd.DataFrame(result))
