import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_wencai_expression_fields("市盈率小于20")
print(pd.DataFrame(result))
