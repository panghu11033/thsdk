import thsdk

thsdk.auth()
result = thsdk.depth(["USHA600519", "USZA300033"])
thsdk.print(result)
