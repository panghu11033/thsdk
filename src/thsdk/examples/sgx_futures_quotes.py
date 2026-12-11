import thsdk

thsdk.auth()
thsdk.print(thsdk.sgx_futures_quotes(limit=5))
