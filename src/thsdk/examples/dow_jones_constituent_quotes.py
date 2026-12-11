import thsdk

thsdk.auth()
thsdk.print(thsdk.dow_jones_constituent_quotes(limit=5))
