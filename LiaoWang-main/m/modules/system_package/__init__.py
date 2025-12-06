"""
系统打包模块
开发者：开发者8
功能：将最终的系统打包为exe可执行文件，运行后可以直接在程序窗口/web浏览器中访问系统
"""
from flask import Blueprint

bp = Blueprint('package', __name__, url_prefix='/package', template_folder='templates')

from . import routes

