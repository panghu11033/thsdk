import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_futures_relations(["USZA300033"])
print(pd.DataFrame(result))
