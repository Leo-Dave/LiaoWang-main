"""
AI数据分析模块（必选）
开发者：开发者6
功能：完成AI数据分析功能，支持更多的AI对话下的数据呈现、报表呈现、数据列表呈现（重点考核提示词能力、模型调用工具能力）
"""
from flask import Blueprint

bp = Blueprint('ai_analysis', __name__, url_prefix='/ai', template_folder='templates')

from . import routes

