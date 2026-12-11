import thsdk

thsdk.auth()
_ = thsdk.get_account_watchlist()
thsdk.print({"状态": "请求完成"})
