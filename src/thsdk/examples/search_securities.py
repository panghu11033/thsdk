import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.search_securities(pattern="同花顺", market="USZA")
print(pd.DataFrame(result))
