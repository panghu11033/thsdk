import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_price_volume_levels(security="USHA600519")
print(pd.DataFrame(result))
