"""
在线聊天模块（必选）
开发者：开发者7
功能：新增加一个在线聊天功能，支持在线多人群聊和私聊功能，支持通过聊天@ai后，让AI播放音乐、播放电影、展示天气、查询数据报表（饼图/柱状图等形式）的功能
"""
from flask import Blueprint
from flask_socketio import SocketIO

bp = Blueprint('chat', __name__, url_prefix='/chat', template_folder='templates')

from . import routes

