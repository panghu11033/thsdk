import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.industry_block_quotes_by_code(["URFI881102"])
print(pd.DataFrame(result))
