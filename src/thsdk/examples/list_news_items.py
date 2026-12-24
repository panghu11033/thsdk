import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_news_items(
    category=thsdk.InfoType.STOCK_INFO,
    security="USHA600519",
    traversal={"mode": "since"},
    summary_mode=thsdk.InfoSummaryMode.ENABLED,
    advertorial=False,
)
print(pd.DataFrame(result.items if result is not None else None))
