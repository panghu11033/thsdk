import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_block_memberships(security="USZA300033")
print(pd.DataFrame(result))
