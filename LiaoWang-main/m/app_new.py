"""
主应用文件 - 整合所有模块
所有开发者开发的模块都会在这里注册
"""
import os
from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

# 导入共享模块
from common.database import init_db
from common.auth import require_login

# 导入所有功能模块的蓝图
from modules.user_center import bp as user_center_bp
from modules.menu_management import bp as menu_bp
from modules.spider_management import bp as spider_bp
from modules.report_management import bp as report_bp
from modules.data_dashboard import bp as dashboard_bp
from modules.ai_analysis import bp as ai_analysis_bp
from modules.online_chat import bp as chat_bp
from modules.system_package import bp as package_bp

# 导入原有功能（如果需要保留）
from baidu_spider import search_sogou_items
import fetcher
import processing


def create_app():
    """创建Flask应用并注册所有蓝图"""
    app = Flask(__name__)
    app.secret_key = os.environ.get("APP_SECRET", "dev-secret")
    app.permanent_session_lifetime = timedelta(minutes=30)
    
    # 初始化数据库
    init_db()
    
    # 注册所有模块的蓝图
    app.register_blueprint(user_center_bp)      # 用户中心模块
    app.register_blueprint(menu_bp)             # 菜单管理模块
    app.register_blueprint(spider_bp)           # 爬虫管理模块
    app.register_blueprint(report_bp)           # 报告管理模块
    app.register_blueprint(dashboard_bp)        # 数据大屏模块
    app.register_blueprint(ai_analysis_bp)       # AI数据分析模块
    app.register_blueprint(chat_bp)             # 在线聊天模块
    app.register_blueprint(package_bp)          # 系统打包模块
    
    # 会话管理中间件
    @app.before_request
    def _session_guard():
        path = request.path or "/"
        if path.startswith("/static/"):
            return None
        user = session.get("user")
        if not user:
            if path.startswith("/api/"):
                return jsonify({"error": "unauthorized"}), 401
            # 允许访问登录和注册页面
            if path not in ("/", "/user/login", "/user/register"):
                return redirect(url_for("user_center.login"))
            return None
        now = datetime.utcnow()
        last = session.get("last_active")
        expired = False
        if last:
            try:
                last_dt = datetime.fromisoformat(last)
                expired = (now - last_dt) > app.permanent_session_lifetime
            except Exception:
                expired = False
        if expired:
            session.pop("user", None)
            session.pop("last_active", None)
            if path.startswith("/api/"):
                return jsonify({"error": "session_expired"}), 401
            return redirect(url_for("user_center.login"))
        session["last_active"] = now.isoformat()
        session.permanent = True
    
    # 首页重定向到控制台
    @app.route("/")
    def index():
        if require_login():
            return redirect(url_for("data_dashboard.data_screen"))
        return redirect(url_for("user_center.login"))
    
    # 保留原有的API路由（如果需要）
    @app.get("/api/search")
    def api_search():
        if not require_login():
            return jsonify({"error": "unauthorized"}), 401
        wd = request.args.get("wd", "").strip()
        try:
            limit = int(request.args.get("limit", 50) or 50)
        except Exception:
            limit = 50
        limit = max(1, min(500, limit))
        if not wd:
            return jsonify({"error": "缺少关键词"}), 400
        try:
            items = search_sogou_items(wd, limit)
            session["last_items"] = items
            session["last_keyword"] = wd
            return jsonify({"items": items, "total": len(items)})
        except Exception as e:
            return jsonify({"error": f"搜索失败: {str(e)}", "items": [], "total": 0}), 200
    
    # 启动后台任务（如果需要）
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        fetcher.start_scheduler(lambda: __import__('common.database').get_db())
        processing.start_proc_scheduler(lambda: __import__('common.database').get_db())
    
    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

