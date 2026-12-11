from datetime import date

import thsdk

thsdk.auth()
thsdk.print(thsdk.market_price_limit_analysis(date(2026, 12, 9)))
