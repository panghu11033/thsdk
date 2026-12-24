import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_ah_relations(security="USHA601318")
print(pd.DataFrame(result))
