import thsdk

thsdk.auth()
thsdk.print(thsdk.resolve_securities(codes=["300033", "600519"]))
