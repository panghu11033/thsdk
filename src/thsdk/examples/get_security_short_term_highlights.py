from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.get_security_short_term_highlights(security="USHA600519")
pprint(result.to_dict() if result is not None else None)
