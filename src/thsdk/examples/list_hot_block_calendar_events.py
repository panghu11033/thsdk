import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_hot_block_calendar_events()
print(pd.DataFrame(result.items if result is not None else None))
