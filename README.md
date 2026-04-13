# NewWorld: 全栈式叙事推演引擎内核 (Story Engine Core)

🚀 **NewWorld** 是一套专为“动态叙事游戏”设计的全栈式后端内核。它不仅支持复杂的剧情推演和属性变动机制，还自带了一个响应式的 H5 前端界面，支持多用户、多存档并行管理，并完美适配 Docker 部署。

---

## ✨ 核心特性

- 🧠 **动态推演引擎**：基于“状态 -> 输入 -> 推演 -> 更新”闭环，支持根据玩家属性动态生成分支选项。
- 📊 **属性变动追踪 (Delta Tracking)**：实时记录每一回合的数值波动（金钱、生命、声望等），前端可实现飘字特效。
- 👥 **多用户/多存档系统**：内置 JWT 鉴权，支持用户创建无限个平行世界，但同时只能激活一个进行游玩。
- 🗄️ **MySQL 数据库支持**：采用 SQLAlchemy ORM，支持高并发持久化存储。
- 📱 **响应式 H5 前端**：兼容 Web 与手机端，具备沉浸式的黑色极简交互设计。
- 🐳 **一键 Docker 部署**：包含完整的 `docker-compose` 配置，一键启动 MySQL 与 FastAPI 环境。

---

## 🏗️ 技术架构

- **后端**: Python 3.9 + FastAPI (高性能异步 Web 框架)
- **数据库**: MySQL 8.0 + SQLAlchemy (ORM)
- **前端**: Vanilla JS + CSS3 (极简、高性能)
- **部署**: Docker + Docker Compose

---

## 🚀 快速启动

### 1. 克隆并进入目录
```bash
git clone git@github.com:luodiao404/newWorld.git
cd newWorld
```

### 2. 使用 Docker 一键部署
```bash
docker-compose up --build -d
```
启动后，访问 `http://localhost:8000` 即可开启你的第一个平行世界。

### 3. 本地开发部署 (非 Docker)
1. 安装依赖：
   ```bash
   pip install -r novel_project/requirements.txt
   ```
2. 修改 `novel_project/core/database.py` 中的 MySQL 连接字符串。
3. 启动应用：
   ```bash
   python novel_project/main.py
   ```

---

## 🛠️ API 接口说明

| 路径 | 方法 | 说明 |
| :--- | :--- | :--- |
| `/auth/register` | POST | 用户注册 |
| `/auth/login` | POST | 用户登录并获取 JWT Token |
| `/world/create` | POST | 创建一个新的平行世界 |
| `/world/activate` | POST | 从存档中选择一个世界激活 |
| `/world/action` | POST | 发送玩家决定并获取推演结果 |
| `/worlds` | POST | 获取当前用户的所有世界列表 |

---

## 📜 许可证

本项目采用 [MIT License](LICENSE) 开源。

## 🤝 贡献与反馈

如果你对本引擎有更好的推演逻辑建议，或者想接入大模型 (LLM)，欢迎提交 Issue 或 Pull Request！

---
*Created by Gemini CLI - Powered by luodiao404*
