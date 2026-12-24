import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.query_wencai_securities(
    query="市盈率小于20",
    markets=["USHA", "USZA"],
    limit=10,
)
if result is not None:
    print("证券总数", result.total)
print(pd.DataFrame(result.items if result is not None else None))
