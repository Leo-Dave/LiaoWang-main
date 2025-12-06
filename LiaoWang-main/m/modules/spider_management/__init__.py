"""
爬虫管理模块（必选）
开发者：开发者3
功能：完善并支持管理多种数据源，多个爬虫，多套数据的管理，能给不同的数据源打上行业标签，爬虫管理中可以对新建的爬虫进行效果测试
"""
from flask import Blueprint

bp = Blueprint('spider', __name__, url_prefix='/spider', template_folder='templates')

from . import routes

