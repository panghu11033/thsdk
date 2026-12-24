import thsdk
import pandas as pd

thsdk.auth()
industry = thsdk.models.USIndustryCategory(
    group="信息技术", name="半导体产品", block=thsdk.models.Block(id=54065),
)
result = thsdk.us_industry_stock_quotes(industry, limit=5)
print(pd.DataFrame(result))
