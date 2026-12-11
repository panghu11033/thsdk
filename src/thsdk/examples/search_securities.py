import thsdk

thsdk.auth()
thsdk.print(thsdk.search_securities(pattern="同花顺", market="USZA"))
