import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.corporate_action("USHA600519", count=10)
print(pd.DataFrame([{"日期": action.Date, "摘要": action.Summary} for action in result or []]))
