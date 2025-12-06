"""
报告管理模块
开发者：开发者4
功能：查询AI生成的报告，支持查看所有生成的报告，添加行业和时间筛选，支持报告PDF文档下载
"""
from flask import Blueprint

bp = Blueprint('report', __name__, url_prefix='/report', template_folder='templates')

from . import routes

