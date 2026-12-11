import thsdk

thsdk.auth()
listings = thsdk.upcoming_ipo_quotes(limit=1)
thsdk.print(thsdk.upcoming_ipo_quotes_by_code([row.ths_code for row in listings or []]))
