"""
共享数据库模块
所有模块都可以使用这个数据库连接
"""
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
DB_PATH = BASE_DIR / "data.db"


def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库表"""
    conn = get_db()
    cur = conn.cursor()
    
    # 用户表
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            role TEXT DEFAULT 'user',
            created_at TEXT,
            updated_at TEXT
        )
        """
    )
    
    # 菜单表（菜单管理模块使用）
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS menus (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            icon TEXT,
            url TEXT,
            parent_id INTEGER DEFAULT 0,
            sort_order INTEGER DEFAULT 0,
            enabled INTEGER DEFAULT 1,
            created_at TEXT
        )
        """
    )
    
    # 数据源表（爬虫管理模块使用）
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS data_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL,
            industry_tag TEXT,
            config_json TEXT,
            enabled INTEGER DEFAULT 1,
            created_at TEXT
        )
        """
    )
    
    # 爬虫表（爬虫管理模块使用）
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS spiders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            source_id INTEGER,
            config_json TEXT,
            test_result TEXT,
            enabled INTEGER DEFAULT 1,
            created_at TEXT
        )
        """
    )
    
    # 报告表（报告管理模块使用）
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            industry TEXT,
            report_type TEXT,
            content_json TEXT,
            pdf_path TEXT,
            created_at TEXT
        )
        """
    )
    
    # 聊天消息表（在线聊天模块使用）
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_id TEXT,
            user_id INTEGER,
            username TEXT,
            message TEXT,
            message_type TEXT DEFAULT 'text',
            created_at TEXT
        )
        """
    )
    
    # 聊天房间表（在线聊天模块使用）
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS chat_rooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            room_type TEXT DEFAULT 'group',
            created_at TEXT
        )
        """
    )
    
    # 原有的表
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS source_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT,
            title TEXT,
            summary TEXT,
            url TEXT,
            cover TEXT,
            created_at TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS fetch_jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            url TEXT NOT NULL,
            frequency_sec INTEGER DEFAULT 0,
            headers_json TEXT,
            enabled INTEGER DEFAULT 1,
            next_run TEXT,
            max_items INTEGER DEFAULT 200
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS fetch_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id INTEGER,
            run_at TEXT,
            status TEXT,
            count INTEGER,
            message TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS fetched_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id INTEGER,
            title TEXT,
            summary TEXT,
            url TEXT,
            cover TEXT,
            raw_json TEXT,
            created_at TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS cleaned_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            summary TEXT,
            url TEXT,
            source TEXT,
            text TEXT,
            created_at TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS analysis_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_at TEXT,
            total INTEGER,
            report_json TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS process_config (
            seconds INTEGER DEFAULT 0
        )
        """
    )
    
    # 初始化默认管理员
    cur.execute("SELECT COUNT(*) AS c FROM users WHERE username=?", ("admin",))
    r = cur.fetchone()
    if not r or r["c"] == 0:
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cur.execute(
            "INSERT INTO users(username, password, role, created_at) VALUES (?, ?, ?, ?)",
            ("admin", "admin888", "admin", now),
        )
    
    conn.commit()
    conn.close()

