import thsdk
import pandas as pd

thsdk.auth()
hot = thsdk.wencai_hot_blocks(kind=thsdk.WencaiHotBlockKind.CONCEPT)
items = (hot.items or []) if hot else []
print("热门概念")
print(pd.DataFrame(items[:5]))
if items and items[0].name:
    block = thsdk.resolve_block(items[0].name)
    if block is not None:
        result = thsdk.block_constituents(block.id, count=10)
        print(items[0].name)
        print(pd.DataFrame(result.securities if result is not None else None))
