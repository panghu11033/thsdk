import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.market_securities("USZA", start=0, count=10)
if result is not None:
    print("证券总数", result.total_count)
print(pd.DataFrame(result.securities if result is not None else None))
