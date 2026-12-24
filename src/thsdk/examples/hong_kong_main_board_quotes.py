import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.hong_kong_main_board_quotes(limit=5)
print(pd.DataFrame(result))
