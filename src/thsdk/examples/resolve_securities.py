import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.resolve_securities(codes=["300033", "600519"])
print(pd.DataFrame(result))
