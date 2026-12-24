from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.get_market_security_names(market="USZA")
pprint(result.to_dict() if result is not None else None)
