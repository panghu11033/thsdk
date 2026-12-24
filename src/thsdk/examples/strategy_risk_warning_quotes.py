from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.strategy_risk_warning_quotes("", limit=5)
pprint(result.to_dict() if result is not None else None)
