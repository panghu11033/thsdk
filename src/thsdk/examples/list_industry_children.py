import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_industry_children(
    industry={"security": {"market": "URFI", "code": "881121"}},
)
print(pd.DataFrame(result))
