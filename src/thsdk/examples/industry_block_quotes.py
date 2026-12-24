import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.industry_block_quotes(limit=5)
print(pd.DataFrame(result))
