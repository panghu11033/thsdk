import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.block_index_quotes_by_code(["URFI885907"])
print(pd.DataFrame(result))
