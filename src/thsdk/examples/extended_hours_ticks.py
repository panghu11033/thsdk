import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.extended_hours_ticks("UNQSAAPL", "pre_market", 10)
print(pd.DataFrame(result))
