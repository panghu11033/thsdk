import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.global_indices("americas", sort_count=5)
print(pd.DataFrame(result.indexes if result is not None else None))
