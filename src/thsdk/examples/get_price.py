import thsdk

thsdk.auth()
result = thsdk.get_price("USHA600519", count=10)
thsdk.print(result, title="贵州茅台 · USHA600519")

response = thsdk.get_price("UIFFTL9999", start_date="20261001", end_date="20261010")
thsdk.print(response, title="30 年期国债期货 · UIFFTL9999")
