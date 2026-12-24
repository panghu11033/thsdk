import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_related_security_performances(security="USZA300033")
print(pd.DataFrame(result))
