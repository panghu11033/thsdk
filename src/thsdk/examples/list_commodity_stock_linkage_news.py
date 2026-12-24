from pprint import pprint

import thsdk

thsdk.auth()
result = thsdk.list_commodity_stock_linkage_news(
    commodity_index={"id": "S004161736"},
)
pprint(result.to_dict() if result is not None else None)
