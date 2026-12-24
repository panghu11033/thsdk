import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_hot_event_news(
    block=885988,
    range="recent",
)
print(pd.DataFrame(result.items if result is not None else None))
