from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.get_security_trading_timeline(security="USHA600519")
pprint(result.to_dict() if result is not None else None)
