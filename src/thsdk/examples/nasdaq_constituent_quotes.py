import thsdk

thsdk.auth()
thsdk.print(thsdk.nasdaq_constituent_quotes(limit=5))
