import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.dragon_tiger_news(limit=5)
print(pd.DataFrame(result))
