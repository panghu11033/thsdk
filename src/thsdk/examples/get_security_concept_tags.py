from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.get_security_concept_tags(security="USZA300033")
pprint(result.to_dict() if result is not None else None)
