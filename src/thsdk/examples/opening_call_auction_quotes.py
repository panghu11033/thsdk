from datetime import date

import thsdk

thsdk.auth()
thsdk.print(thsdk.opening_call_auction_quotes("USHA600519", date(2026, 12, 9)))
