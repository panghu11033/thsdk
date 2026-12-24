from datetime import date

from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.market_price_limit_analysis(date(2026, 12, 9))
pprint(result.to_dict() if result is not None else None)
