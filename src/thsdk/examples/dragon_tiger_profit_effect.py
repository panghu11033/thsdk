import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.dragon_tiger_profit_effect(-5, 0)
if result is not None:
    print("券商营业部数", result.brokerage_count)
print(pd.DataFrame(result.points if result is not None else None))
