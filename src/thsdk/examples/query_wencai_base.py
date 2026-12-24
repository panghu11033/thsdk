import thsdk
import pandas as pd

result = thsdk.query_wencai_base("贵州茅台、平安银行、并行科技")
if result is not None:
    print("证券总数", result.total)
print(pd.DataFrame(result.items if result is not None else None))
