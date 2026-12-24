import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.get_price(
    "USHA600519",
    frequency="daily",
    count=5,
    fq="pre",
)

df = pd.DataFrame(result)
print(df)
