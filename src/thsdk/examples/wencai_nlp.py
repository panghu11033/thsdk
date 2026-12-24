from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.wencai_nlp(
    "市盈率小于20",
    markets=["USHA", "USZA"],
    limit=10,
)
pprint(result.to_dict() if result is not None else None)
