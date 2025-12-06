"""
用户中心模块
开发者：开发者1
功能：用户的新增/删除/修改、登录/注册等
"""
from flask import Blueprint

# 创建蓝图，url_prefix 定义该模块的路由前缀
bp = Blueprint('user_center', __name__, url_prefix='/user', template_folder='templates')

# 导入路由（避免循环导入）
from . import routes

