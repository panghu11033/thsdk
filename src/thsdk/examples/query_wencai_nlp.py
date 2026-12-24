from pprint import pprint

import thsdk

result = thsdk.query_wencai_nlp("贵州茅台的收盘价、所属同花顺行业")
pprint(result.to_dict() if result is not None else None)
