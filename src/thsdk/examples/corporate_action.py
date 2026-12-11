import thsdk

thsdk.auth()
result = thsdk.corporate_action("USHA600519", count=10)
thsdk.print([{"日期": action.Date, "摘要": action.Summary} for action in result or []])
