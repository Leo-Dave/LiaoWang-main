"""
菜单管理模块
开发者：开发者2
功能：实现左侧菜单动态管理功能
"""
from flask import Blueprint

bp = Blueprint('menu', __name__, url_prefix='/menu', template_folder='templates')

from . import routes

