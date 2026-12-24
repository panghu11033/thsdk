import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.list_block_descriptions(blocks=["URFI885338"])
print(pd.DataFrame(result))
