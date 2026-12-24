import thsdk
import pandas as pd

thsdk.auth()

watchlist = thsdk.watchlist()
groups = thsdk.watchlist_groups()

securities = (watchlist.securities or []) if watchlist else []
group_items = (groups.groups or {}) if groups else {}
print("自选证券数", len(securities))
if group_items:
    print(pd.DataFrame([
        {"分组": group.name, "证券数": len(group.securities or [])}
        for group in group_items.values() if group is not None
    ]))

if securities:
    result = thsdk.get_price(securities[0], count=5)
    print(securities[0])
    print(pd.DataFrame(result))
