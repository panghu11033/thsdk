import thsdk

result = thsdk.auth_qrcode()
print("登录成功" if result else "登录失败")
