
def login(username, password):
    # 1. 检查输入类型
    if not isinstance(username, str) or not isinstance(password, str):
        return {
            "success": False,
            "message": "用户名和密码必须是字符串"
        }

    # 2. 检查输入是否为空
    if not username.strip() or not password:
        return {
            "success": False,
            "message": "用户名或密码不能为空"
        }

    # 3. 模拟账号密码验证
    if username == "admin" and password == "123456":
        return {
            "success": True,
            "message": "登录成功"
        }

    # 4. 验证失败
    return {
        "success": False,
        "message": "用户名或密码错误"
    }
