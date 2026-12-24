import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.rank_block_securities(
    block=61322,
    sort_begin=0,
    sort_count=10,
    sort_id="55",
    sort_order="D",
)
if result is not None:
    print("证券总数", result.total_count)
print(pd.DataFrame(result.securities if result is not None else None))
