from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.get_security_popularity_rank(security="USZA300033")
pprint(result.to_dict() if result is not None else None)
