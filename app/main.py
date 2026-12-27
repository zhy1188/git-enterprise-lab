def login(username, password):
    if not username or not password:
        return {
            "success": False,
            "message": "用户名或密码不能为空"
        }

    return {
        "success": True,
        "message": "登录成功"
    }