import thsdk
import pandas as pd

result = thsdk.us_industry_categories()
print(pd.DataFrame(result))
