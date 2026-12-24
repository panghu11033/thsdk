import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_securities_by_realtime_signal(
    markets=["USHA", "USZA"],
    signal="limit_up",
)
print(pd.DataFrame(result))
