import thsdk

thsdk.auth()
mapping = thsdk.industry("USZA300033")
thsdk.print(mapping)
if mapping is not None:
    thsdk.print(thsdk.industry_children(mapping.industry), title="子行业")
