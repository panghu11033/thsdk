import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_wencai_hot_blocks(kind="concept")
print(pd.DataFrame(result.items if result is not None else None))
