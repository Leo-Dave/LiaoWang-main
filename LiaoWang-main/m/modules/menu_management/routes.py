"""
菜单管理模块 - 路由定义
开发者：开发者2
"""
from flask import render_template, request, jsonify
from datetime import datetime
from . import bp
from ...common.database import get_db
from ...common.auth import login_required


@bp.route('/list')
@login_required
def menu_list():
    """菜单列表"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM menus ORDER BY sort_order, id")
    menus = cur.fetchall()
    conn.close()
    return render_template('menu_management/menu_list.html', menus=menus)


@bp.route('/add', methods=['POST'])
@login_required
def menu_add():
    """添加菜单"""
    data = request.get_json()
    name = data.get('name', '').strip()
    icon = data.get('icon', '').strip()
    url = data.get('url', '').strip()
    parent_id = int(data.get('parent_id', 0))
    sort_order = int(data.get('sort_order', 0))
    
    if not name:
        return jsonify({'error': '菜单名称不能为空'}), 400
    
    conn = get_db()
    cur = conn.cursor()
    now = datetime.utcnow().isoformat()
    cur.execute(
        "INSERT INTO menus(name, icon, url, parent_id, sort_order, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (name, icon, url, parent_id, sort_order, now)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'ok': True, 'message': '菜单添加成功'})


@bp.route('/edit/<int:menu_id>', methods=['POST'])
@login_required
def menu_edit(menu_id):
    """编辑菜单"""
    data = request.get_json()
    name = data.get('name', '').strip()
    icon = data.get('icon', '').strip()
    url = data.get('url', '').strip()
    parent_id = int(data.get('parent_id', 0))
    sort_order = int(data.get('sort_order', 0))
    enabled = int(data.get('enabled', 1))
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE menus SET name=?, icon=?, url=?, parent_id=?, sort_order=?, enabled=? WHERE id=?",
        (name, icon, url, parent_id, sort_order, enabled, menu_id)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'ok': True, 'message': '菜单更新成功'})


@bp.route('/delete/<int:menu_id>', methods=['POST'])
@login_required
def menu_delete(menu_id):
    """删除菜单"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM menus WHERE id=?", (menu_id,))
    conn.commit()
    conn.close()
    return jsonify({'ok': True, 'message': '菜单删除成功'})


@bp.route('/api/list')
@login_required
def api_menu_list():
    """获取菜单列表API（供前端动态加载菜单使用）"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM menus WHERE enabled=1 ORDER BY sort_order, id")
    menus = cur.fetchall()
    conn.close()
    
    # 转换为字典列表
    menu_list = []
    for menu in menus:
        menu_list.append({
            'id': menu['id'],
            'name': menu['name'],
            'icon': menu['icon'],
            'url': menu['url'],
            'parent_id': menu['parent_id'],
            'sort_order': menu['sort_order']
        })
    
    return jsonify({'menus': menu_list})

