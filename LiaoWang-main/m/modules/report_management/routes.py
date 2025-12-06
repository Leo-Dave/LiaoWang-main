"""
报告管理模块 - 路由定义
开发者：开发者4
"""
from flask import render_template, request, jsonify, send_file, redirect, url_for
from datetime import datetime
import json
import os
from pathlib import Path
from . import bp
from ...common.database import get_db
from ...common.auth import login_required


@bp.route('/list')
@login_required
def report_list():
    """报告列表"""
    industry = request.args.get('industry', '').strip()
    date_from = request.args.get('date_from', '').strip()
    date_to = request.args.get('date_to', '').strip()
    
    conn = get_db()
    cur = conn.cursor()
    
    sql = "SELECT * FROM reports WHERE 1=1"
    params = []
    
    if industry:
        sql += " AND industry=?"
        params.append(industry)
    
    if date_from:
        sql += " AND created_at >= ?"
        params.append(date_from)
    
    if date_to:
        sql += " AND created_at <= ?"
        params.append(date_to)
    
    sql += " ORDER BY created_at DESC"
    
    cur.execute(sql, params)
    reports = cur.fetchall()
    conn.close()
    
    return render_template('report_management/report_list.html', 
                         reports=reports, industry=industry, 
                         date_from=date_from, date_to=date_to)


@bp.route('/download/<int:report_id>')
@login_required
def report_download(report_id):
    """下载报告PDF"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT pdf_path FROM reports WHERE id=?", (report_id,))
    report = cur.fetchone()
    conn.close()
    
    if not report or not report['pdf_path']:
        return jsonify({'error': '报告不存在或PDF文件不存在'}), 404
    
    pdf_path = Path(report['pdf_path'])
    if not pdf_path.exists():
        return jsonify({'error': 'PDF文件不存在'}), 404
    
    return send_file(str(pdf_path), as_attachment=True, download_name=f"report_{report_id}.pdf")


@bp.route('/view/<int:report_id>')
@login_required
def report_view(report_id):
    """查看报告详情"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reports WHERE id=?", (report_id,))
    report = cur.fetchone()
    conn.close()
    
    if not report:
        return redirect(url_for('report.report_list'))
    
    content = {}
    if report['content_json']:
        try:
            content = json.loads(report['content_json'])
        except:
            pass
    
    return render_template('report_management/report_view.html', report=report, content=content)

