import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_ticks(
    security="USHA600519",
    window={"count": 10},
)
print(pd.DataFrame(result))
