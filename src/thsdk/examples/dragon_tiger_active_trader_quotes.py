from datetime import date

import thsdk

thsdk.auth()
thsdk.print(thsdk.dragon_tiger_active_trader_quotes(date(2026, 12, 9), limit=5))
