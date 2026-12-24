import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.news(page=1, page_size=10)
if result is not None:
    print("快讯总数", result.total)
print(pd.DataFrame(result.items if result is not None else None))
