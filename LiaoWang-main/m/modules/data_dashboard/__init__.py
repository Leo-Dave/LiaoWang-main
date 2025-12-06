"""
数据大屏模块
开发者：开发者5
功能：完善炫酷的仪表盘大屏，可以支持2d地图，3d地球，列表，饼图，柱状图等图表的展示，支持通过AI大模型驱动数据报表的分析、显示
"""
from flask import Blueprint

bp = Blueprint('dashboard', __name__, url_prefix='/dashboard', template_folder='templates')

from . import routes

