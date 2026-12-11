import thsdk

result = thsdk.method_inventory()
thsdk.print([{"方法": name} for name in result], max_rows=None)
