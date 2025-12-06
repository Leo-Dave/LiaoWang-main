"""
爬虫管理模块 - 路由定义
开发者：开发者3
"""
from flask import render_template, request, jsonify
from datetime import datetime
import json
from . import bp
from ...common.database import get_db
from ...common.auth import login_required


@bp.route('/sources')
@login_required
def source_list():
    """数据源列表"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM data_sources ORDER BY id DESC")
    sources = cur.fetchall()
    conn.close()
    return render_template('spider_management/source_list.html', sources=sources)


@bp.route('/sources/add', methods=['POST'])
@login_required
def source_add():
    """添加数据源"""
    data = request.get_json()
    name = data.get('name', '').strip()
    source_type = data.get('type', '').strip()
    industry_tag = data.get('industry_tag', '').strip()
    config = data.get('config', {})
    
    if not name or not source_type:
        return jsonify({'error': '数据源名称和类型不能为空'}), 400
    
    conn = get_db()
    cur = conn.cursor()
    now = datetime.utcnow().isoformat()
    cur.execute(
        "INSERT INTO data_sources(name, type, industry_tag, config_json, created_at) VALUES (?, ?, ?, ?, ?)",
        (name, source_type, industry_tag, json.dumps(config), now)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'ok': True, 'message': '数据源添加成功'})


@bp.route('/spiders')
@login_required
def spider_list():
    """爬虫列表"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT s.*, ds.name as source_name, ds.industry_tag 
        FROM spiders s 
        LEFT JOIN data_sources ds ON s.source_id = ds.id 
        ORDER BY s.id DESC
    """)
    spiders = cur.fetchall()
    conn.close()
    return render_template('spider_management/spider_list.html', spiders=spiders)


@bp.route('/spiders/add', methods=['POST'])
@login_required
def spider_add():
    """添加爬虫"""
    data = request.get_json()
    name = data.get('name', '').strip()
    source_id = int(data.get('source_id', 0))
    config = data.get('config', {})
    
    if not name:
        return jsonify({'error': '爬虫名称不能为空'}), 400
    
    conn = get_db()
    cur = conn.cursor()
    now = datetime.utcnow().isoformat()
    cur.execute(
        "INSERT INTO spiders(name, source_id, config_json, created_at) VALUES (?, ?, ?, ?)",
        (name, source_id, json.dumps(config), now)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'ok': True, 'message': '爬虫添加成功'})


@bp.route('/spiders/test/<int:spider_id>', methods=['POST'])
@login_required
def spider_test(spider_id):
    """测试爬虫效果"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM spiders WHERE id=?", (spider_id,))
    spider = cur.fetchone()
    
    if not spider:
        conn.close()
        return jsonify({'error': '爬虫不存在'}), 404
    
    # TODO: 实现爬虫测试逻辑
    # 这里开发者3需要实现具体的测试功能
    test_result = {
        'status': 'success',
        'message': '测试完成',
        'data_count': 0,
        'test_time': datetime.utcnow().isoformat()
    }
    
    # 保存测试结果
    cur.execute(
        "UPDATE spiders SET test_result=? WHERE id=?",
        (json.dumps(test_result), spider_id)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'ok': True, 'result': test_result})

