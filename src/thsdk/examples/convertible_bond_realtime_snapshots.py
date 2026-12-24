import thsdk
import pandas as pd

thsdk.auth()
result = thsdk.convertible_bond_realtime_snapshots(["USHD113678"])
print(pd.DataFrame(result.bonds if result is not None else None))
