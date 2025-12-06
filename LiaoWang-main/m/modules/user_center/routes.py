"""
用户中心模块 - 路由定义
开发者：开发者1
"""
from flask import render_template, request, redirect, url_for, session, jsonify
from datetime import datetime
from . import bp
from ...common.database import get_db
from ...common.auth import login_required


@bp.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        email = request.form.get('email', '').strip()
        
        if not username or not password:
            return render_template('user_center/register.html', error='用户名和密码不能为空')
        
        conn = get_db()
        cur = conn.cursor()
        
        # 检查用户名是否已存在
        cur.execute("SELECT id FROM users WHERE username=?", (username,))
        if cur.fetchone():
            conn.close()
            return render_template('user_center/register.html', error='用户名已存在')
        
        # 创建新用户
        now = datetime.utcnow().isoformat()
        cur.execute(
            "INSERT INTO users(username, password, email, created_at) VALUES (?, ?, ?, ?)",
            (username, password, email, now)
        )
        conn.commit()
        conn.close()
        
        return redirect(url_for('user_center.login'))
    
    return render_template('user_center/register.html')


@bp.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )
        row = cur.fetchone()
        conn.close()
        
        if row:
            session['user'] = username
            session['user_id'] = row['id']
            session['last_active'] = datetime.utcnow().isoformat()
            session.permanent = True
            return redirect(url_for('dashboard'))
        
        return render_template('user_center/login.html', error='用户名或密码错误')
    
    return render_template('user_center/login.html')


@bp.route('/list')
@login_required
def user_list():
    """用户列表"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, username, email, role, created_at FROM users ORDER BY id DESC")
    users = cur.fetchall()
    conn.close()
    return render_template('user_center/user_list.html', users=users)


@bp.route('/add', methods=['GET', 'POST'])
@login_required
def user_add():
    """添加用户"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        email = request.form.get('email', '').strip()
        role = request.form.get('role', 'user').strip()
        
        if not username or not password:
            return jsonify({'error': '用户名和密码不能为空'}), 400
        
        conn = get_db()
        cur = conn.cursor()
        
        # 检查用户名是否已存在
        cur.execute("SELECT id FROM users WHERE username=?", (username,))
        if cur.fetchone():
            conn.close()
            return jsonify({'error': '用户名已存在'}), 400
        
        now = datetime.utcnow().isoformat()
        cur.execute(
            "INSERT INTO users(username, password, email, role, created_at) VALUES (?, ?, ?, ?, ?)",
            (username, password, email, role, now)
        )
        conn.commit()
        conn.close()
        
        return jsonify({'ok': True, 'message': '用户创建成功'})
    
    return render_template('user_center/user_add.html')


@bp.route('/edit/<int:user_id>', methods=['GET', 'POST'])
@login_required
def user_edit(user_id):
    """编辑用户"""
    conn = get_db()
    cur = conn.cursor()
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        role = request.form.get('role', 'user').strip()
        password = request.form.get('password', '').strip()
        
        now = datetime.utcnow().isoformat()
        if password:
            cur.execute(
                "UPDATE users SET username=?, email=?, role=?, password=?, updated_at=? WHERE id=?",
                (username, email, role, password, now, user_id)
            )
        else:
            cur.execute(
                "UPDATE users SET username=?, email=?, role=?, updated_at=? WHERE id=?",
                (username, email, role, now, user_id)
            )
        conn.commit()
        conn.close()
        
        return jsonify({'ok': True, 'message': '用户更新成功'})
    
    cur.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()
    conn.close()
    
    if not user:
        return redirect(url_for('user_center.user_list'))
    
    return render_template('user_center/user_edit.html', user=user)


@bp.route('/delete/<int:user_id>', methods=['POST'])
@login_required
def user_delete(user_id):
    """删除用户"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
    return jsonify({'ok': True, 'message': '用户删除成功'})


@bp.route('/logout')
def logout():
    """退出登录"""
    session.pop('user', None)
    session.pop('user_id', None)
    return redirect(url_for('user_center.login'))

