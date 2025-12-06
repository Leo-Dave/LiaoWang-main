# 模块化开发指南

## 📁 项目结构

```
m/
├── app_new.py              # 主应用文件（整合所有模块）
├── app.py                  # 原有应用文件（保留作为参考）
├── common/                 # 共享模块（所有开发者共用）
│   ├── __init__.py
│   ├── database.py        # 数据库连接和初始化
│   └── auth.py            # 认证相关工具
├── modules/                # 功能模块目录
│   ├── user_center/       # 模块1：用户中心（开发者1）
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   ├── menu_management/   # 模块2：菜单管理（开发者2）
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   ├── spider_management/ # 模块3：爬虫管理（开发者3）【必选】
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   ├── report_management/  # 模块4：报告管理（开发者4）
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   ├── data_dashboard/     # 模块5：数据大屏（开发者5）
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   ├── ai_analysis/        # 模块6：AI数据分析（开发者6）【必选】
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   ├── online_chat/        # 模块7：在线聊天（开发者7）【必选】
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   └── system_package/     # 模块8：系统打包（开发者8）
│       ├── __init__.py
│       ├── routes.py
│       └── templates/
└── templates/              # 全局模板（保留原有）
```

## 🎯 开发规范

### 1. 模块独立性
- ✅ 每个模块在自己的文件夹中独立开发
- ✅ 每个模块使用Flask Blueprint组织路由
- ✅ 模块之间通过共享的`common`模块通信
- ✅ 避免直接导入其他模块的代码

### 2. 共享资源使用
- ✅ 数据库连接：使用`common.database.get_db()`
- ✅ 认证检查：使用`common.auth.login_required`装饰器
- ✅ 数据库初始化：已在`common.database.init_db()`中完成

### 3. 路由命名规范
- 模块路由前缀：`/模块名`
- 例如：用户中心模块的路由为`/user/*`
- 蓝图名称：使用模块的英文名（如`user_center`）

### 4. 模板文件
- 每个模块的模板放在`modules/模块名/templates/`目录下
- 模板路径：`render_template('模块名/模板名.html')`

## 📝 各模块开发任务

### 模块1：用户中心（开发者1）
**文件夹**：`modules/user_center/`

**功能要求**：
- 用户注册
- 用户登录
- 用户列表
- 用户新增/删除/修改

**已提供**：
- ✅ 基础路由框架
- ✅ 数据库表结构
- ✅ 登录/注册功能示例

**需要完善**：
- 前端模板页面
- 用户权限管理
- 密码加密存储

---

### 模块2：菜单管理（开发者2）
**文件夹**：`modules/menu_management/`

**功能要求**：
- 菜单的增删改查
- 支持菜单排序
- 支持父子菜单
- 动态加载到左侧导航

**已提供**：
- ✅ 基础路由框架
- ✅ 数据库表结构
- ✅ API接口

**需要完善**：
- 前端管理界面
- 菜单树形结构展示
- 与base.html集成

---

### 模块3：爬虫管理（开发者3）【必选】
**文件夹**：`modules/spider_management/`

**功能要求**：
- 管理多种数据源
- 管理多个爬虫
- 管理多套数据
- 给数据源打行业标签
- 爬虫效果测试

**已提供**：
- ✅ 基础路由框架
- ✅ 数据库表结构（data_sources, spiders）

**需要完善**：
- 数据源管理界面
- 爬虫配置界面
- 爬虫测试功能实现
- 数据管理功能

---

### 模块4：报告管理（开发者4）
**文件夹**：`modules/report_management/`

**功能要求**：
- 查询AI生成的报告
- 行业和时间筛选
- 报告PDF下载

**已提供**：
- ✅ 基础路由框架
- ✅ 数据库表结构

**需要完善**：
- 报告列表页面
- 筛选功能
- PDF生成和下载功能

---

### 模块5：数据大屏（开发者5）
**文件夹**：`modules/data_dashboard/`

**功能要求**：
- 炫酷的仪表盘大屏
- 支持2D地图、3D地球
- 支持列表、饼图、柱状图等
- AI大模型驱动数据分析

**已提供**：
- ✅ 基础路由框架
- ✅ API接口框架

**需要完善**：
- 大屏页面设计
- 图表组件集成（ECharts等）
- 地图组件集成
- AI分析功能

---

### 模块6：AI数据分析（开发者6）【必选】
**文件夹**：`modules/ai_analysis/`

**功能要求**：
- AI对话下的数据呈现
- 报表呈现
- 数据列表呈现
- 重点考核提示词能力、模型调用工具能力

**已提供**：
- ✅ 基础路由框架
- ✅ API接口框架

**需要完善**：
- AI模型集成（OpenAI/文心一言等）
- 提示词工程
- 数据解析和呈现
- 图表生成

---

### 模块7：在线聊天（开发者7）【必选】
**文件夹**：`modules/online_chat/`

**功能要求**：
- 多人群聊
- 私聊功能
- @AI功能调用：
  - 播放音乐
  - 播放电影
  - 展示天气
  - 查询数据报表（饼图/柱状图）

**已提供**：
- ✅ 基础路由框架
- ✅ 数据库表结构（chat_rooms, chat_messages）
- ✅ AI命令处理框架

**需要完善**：
- WebSocket实时通信（使用Flask-SocketIO）
- 聊天界面
- AI功能调用实现
- 音乐/电影/天气/报表功能集成

---

### 模块8：系统打包（开发者8）
**文件夹**：`modules/system_package/`

**功能要求**：
- 将系统打包为exe可执行文件
- 运行后可在程序窗口/web浏览器中访问

**已提供**：
- ✅ 基础路由框架

**需要完善**：
- PyInstaller配置
- 打包脚本
- 测试exe文件

---

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install flask flask-socketio pyinstaller
```

### 2. 运行应用
```bash
# 使用新的模块化应用
python app_new.py

# 或使用原有应用（参考）
python app.py
```

### 3. 访问系统
- 打开浏览器访问：`http://localhost:5000`
- 默认管理员账号：`admin` / `admin888`

## 🔧 开发流程

### 对于每个开发者：

1. **进入自己的模块文件夹**
   ```bash
   cd modules/你的模块名/
   ```

2. **开发自己的功能**
   - 在`routes.py`中添加路由
   - 在`templates/`中创建HTML模板
   - 如需静态资源，创建`static/`文件夹

3. **使用共享资源**
   ```python
   from ...common.database import get_db
   from ...common.auth import login_required
   
   @bp.route('/your-route')
   @login_required
   def your_function():
       conn = get_db()
       # 你的代码
   ```

4. **测试你的模块**
   - 启动应用：`python app_new.py`
   - 访问你的路由测试功能

5. **提交代码**
   - 只提交自己模块文件夹的代码
   - 不要修改其他模块的代码
   - 如需修改共享模块，需团队讨论

## ⚠️ 注意事项

1. **不要直接修改其他模块的代码**
2. **不要修改`app_new.py`中其他模块的注册部分**
3. **如需添加新的数据库表，在`common/database.py`的`init_db()`中添加**
4. **模块之间的数据交互通过数据库或API进行**
5. **保持代码风格一致，添加必要的注释**

## 📞 协作建议

1. 使用Git进行版本控制
2. 每个开发者创建自己的分支
3. 定期合并代码，解决冲突
4. 共享模块的修改需要团队讨论

## 🎉 完成标准

- ✅ 所有模块功能完整实现
- ✅ 前端界面美观实用
- ✅ 代码规范，注释清晰
- ✅ 可以成功打包为exe
- ✅ 系统可以正常运行

---

**祝开发顺利！** 🚀

