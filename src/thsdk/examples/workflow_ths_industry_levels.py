import thsdk
import pandas as pd

thsdk.auth()
mapping = thsdk.industry("USZA300033")
print(mapping)
if mapping is not None:
    children = thsdk.industry_children(mapping.industry)
    print("子行业")
    print(pd.DataFrame(children))
