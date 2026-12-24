import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.rank_securities_by_popularity(type=1)
print(pd.DataFrame(result.items if result is not None else None))
