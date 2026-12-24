import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.resolve_wencai_securities(
    query="市盈率小于20",
    limit=10,
)
print(pd.DataFrame(result.items if result is not None else None))
