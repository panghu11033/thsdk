import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_security_research_reports(
    security="USHA600519",
    traversal={"mode": "page"},
)
print(pd.DataFrame(result.items if result is not None else None))
