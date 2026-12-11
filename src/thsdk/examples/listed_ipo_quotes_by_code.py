import thsdk

thsdk.auth()
listings = thsdk.listed_ipo_quotes(limit=1)
thsdk.print(thsdk.listed_ipo_quotes_by_code([row.ths_code for row in listings or []]))
