"""
系统打包模块 - 路由定义
开发者：开发者8
"""
from flask import render_template, request, jsonify
from . import bp
from ...common.auth import login_required


@bp.route('/build')
@login_required
def build_package():
    """打包系统页面"""
    return render_template('system_package/build.html')


@bp.route('/api/build', methods=['POST'])
@login_required
def api_build():
    """执行打包API"""
    # TODO: 开发者8需要实现打包逻辑
    # 使用PyInstaller或其他工具将Flask应用打包为exe
    # 需要包含：
    # 1. Flask应用
    # 2. 所有依赖
    # 3. 数据库文件
    # 4. 静态资源
    # 5. 模板文件
    
    return jsonify({
        'ok': True,
        'message': '打包功能待实现',
        'instructions': [
            '1. 安装PyInstaller: pip install pyinstaller',
            '2. 创建spec文件配置打包选项',
            '3. 执行打包命令',
            '4. 测试exe文件'
        ]
    })

