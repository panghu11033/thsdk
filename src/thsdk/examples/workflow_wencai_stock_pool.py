import thsdk
import pandas as pd

thsdk.auth()
selection = thsdk.query_wencai_securities(
    query="市盈率小于20", markets=["USHA", "USZA"], limit=20,
)
items = (selection.items or []) if selection else []
print("本次股票池证券数", len(items))
if items:
    ranking = thsdk.sort_securities(
        [item.ths_code for item in items],
        sort_count=10, sort_id="199112", sort_order="D",
    )
    if ranking:
        snapshots = thsdk.financial_snapshots(
            [item.ths_code for item in ranking.securities or []],
            ["total_shares", "float_shares", "net_asset_per_share"],
        )
        print(pd.DataFrame(snapshots))
