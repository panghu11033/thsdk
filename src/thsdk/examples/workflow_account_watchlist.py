import thsdk

thsdk.auth()

watchlist = thsdk.watchlist()
groups = thsdk.watchlist_groups()

securities = (watchlist.securities or []) if watchlist else []
group_items = (groups.groups or {}) if groups else {}
thsdk.print({"自选证券数": len(securities)})
if group_items:
    thsdk.print([
        {"分组": group.name, "证券数": len(group.securities or [])}
        for group in group_items.values() if group is not None
    ])

if securities:
    thsdk.print(thsdk.get_price(securities[0], count=5), title=securities[0])
