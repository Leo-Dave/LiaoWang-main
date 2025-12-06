"""
共享认证模块
"""
from functools import wraps
from flask import session, jsonify, redirect, url_for


def require_login():
    """检查用户是否已登录"""
    return "user" in session


def login_required(f):
    """装饰器：要求登录"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not require_login():
            from flask import request
            if request.path.startswith("/api/"):
                return jsonify({"error": "unauthorized"}), 401
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated_function

