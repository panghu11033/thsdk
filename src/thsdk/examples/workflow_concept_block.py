import thsdk

thsdk.auth()
hot = thsdk.wencai_hot_blocks(kind=thsdk.WencaiHotBlockKind.CONCEPT)
items = (hot.items or []) if hot else []
thsdk.print(items[:5], title="热门概念")
if items and items[0].name:
    block = thsdk.resolve_block(items[0].name)
    if block is not None:
        thsdk.print(thsdk.block_constituents(block.id, count=10), title=items[0].name)
