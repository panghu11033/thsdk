import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_market_securities(
    market="USZA",
    sort_begin=0,
    sort_count=10,
)
if result is not None:
    print("证券总数", result.total_count)
print(pd.DataFrame(result.securities if result is not None else None))
