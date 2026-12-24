import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_news_markers(
    security="USHA600519",
    timeline="historical",
)
print(pd.DataFrame(result.items if result is not None else None))
