"""
在线聊天模块 - 路由定义
开发者：开发者7
"""
from flask import render_template, request, jsonify, session
from datetime import datetime
from . import bp
from ...common.database import get_db
from ...common.auth import login_required


@bp.route('/room/<room_id>')
@login_required
def chat_room(room_id):
    """聊天房间页面"""
    conn = get_db()
    cur = conn.cursor()
    
    # 获取房间信息
    cur.execute("SELECT * FROM chat_rooms WHERE id=?", (room_id,))
    room = cur.fetchone()
    
    # 获取历史消息
    cur.execute(
        "SELECT * FROM chat_messages WHERE room_id=? ORDER BY created_at DESC LIMIT 100",
        (room_id,)
    )
    messages = cur.fetchall()
    conn.close()
    
    return render_template('online_chat/room.html', room=room, messages=messages)


@bp.route('/rooms')
@login_required
def chat_rooms():
    """聊天房间列表"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM chat_rooms ORDER BY created_at DESC")
    rooms = cur.fetchall()
    conn.close()
    return render_template('online_chat/rooms.html', rooms=rooms)


@bp.route('/api/send', methods=['POST'])
@login_required
def api_send_message():
    """发送消息API"""
    data = request.get_json()
    room_id = data.get('room_id', '')
    message = data.get('message', '').strip()
    message_type = data.get('type', 'text')
    
    if not message or not room_id:
        return jsonify({'error': '消息内容和房间ID不能为空'}), 400
    
    user_id = session.get('user_id')
    username = session.get('user')
    
    conn = get_db()
    cur = conn.cursor()
    now = datetime.utcnow().isoformat()
    
    # 检查是否@AI
    if '@ai' in message.lower() or '@AI' in message:
        # TODO: 开发者7需要实现AI功能调用逻辑
        # 解析消息，识别意图（播放音乐、播放电影、展示天气、查询数据报表等）
        # 调用相应的功能模块
        ai_response = handle_ai_command(message)
        
        # 保存AI响应消息
        cur.execute(
            "INSERT INTO chat_messages(room_id, user_id, username, message, message_type, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (room_id, 0, 'AI助手', ai_response, 'ai_response', now)
        )
    
    # 保存用户消息
    cur.execute(
        "INSERT INTO chat_messages(room_id, user_id, username, message, message_type, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (room_id, user_id, username, message, message_type, now)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'ok': True, 'message': '消息发送成功'})


def handle_ai_command(message):
    """
    处理AI命令
    开发者7需要实现这个函数，解析消息并调用相应功能
    例如：
    - "@AI 播放一首音乐" -> 调用音乐播放功能
    - "@AI 播放电影" -> 调用电影播放功能
    - "@AI 今天天气怎么样" -> 调用天气查询功能
    - "@AI 显示数据报表" -> 调用数据报表功能
    """
    message_lower = message.lower()
    
    if '音乐' in message_lower or 'music' in message_lower:
        # TODO: 调用音乐播放功能
        return "正在为您播放音乐..."
    
    elif '电影' in message_lower or 'movie' in message_lower:
        # TODO: 调用电影播放功能
        return "正在为您播放电影..."
    
    elif '天气' in message_lower or 'weather' in message_lower:
        # TODO: 调用天气查询功能
        return "今天天气晴朗，温度25°C..."
    
    elif '报表' in message_lower or 'report' in message_lower or '图表' in message_lower:
        # TODO: 调用数据报表功能，返回图表数据
        return "正在为您生成数据报表..."
    
    else:
        return "抱歉，我没有理解您的指令。您可以尝试：播放音乐、播放电影、查询天气、显示报表等。"

