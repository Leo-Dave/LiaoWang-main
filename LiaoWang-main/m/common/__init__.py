"""
共享模块 - 所有开发者都可以使用
包含数据库连接、工具函数等
"""
from .database import get_db, init_db
from .auth import require_login

__all__ = ['get_db', 'init_db', 'require_login']

