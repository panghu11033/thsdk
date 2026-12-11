from datetime import date

import thsdk

thsdk.auth()
thsdk.print(thsdk.market_call_auction_overview("USHI1A0001", date(2026, 12, 9)))
