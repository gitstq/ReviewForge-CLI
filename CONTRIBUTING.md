# 🤝 贡献指南

感谢您对 ReviewForge-CLI 的关注！我们欢迎任何形式的贡献。

## 📋 目录

- [行为准则](#行为准则)
- [如何贡献](#如何贡献)
- [开发环境设置](#开发环境设置)
- [提交规范](#提交规范)
- [报告问题](#报告问题)
- [功能请求](#功能请求)

## 📜 行为准则

请尊重所有参与社区讨论的成员。我们致力于打造一个友好、包容的社区。

## 🔧 如何贡献

### 🐛 修复 Bug

1. 在 GitHub Issues 中查找或创建一个 Bug 问题
2. Fork 本仓库并创建新分支
3. 修复 Bug 并添加测试
4. 提交 Pull Request

### ✨ 添加新功能

1. 在 GitHub Issues 中创建一个 Feature Request
2. 等待功能被确认后再开始开发
3. Fork 本仓库并创建新分支
4. 实现新功能并添加测试
5. 提交 Pull Request

### 📚 改进文档

- 文档改进（如 README、代码注释）
- 教程或使用指南
- 翻译改进

## 🛠️ 开发环境设置

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/ReviewForge-CLI.git
cd ReviewForge-CLI

# 2. 创建虚拟环境（可选）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 3. 运行测试
python -m pytest tests/

# 4. 运行程序
python reviewforge.py
```

## 📝 提交规范

请使用 Conventional Commits 规范：

```
feat: 新功能
fix: 修复问题
docs: 文档更新
style: 代码格式调整（不影响功能）
refactor: 代码重构
test: 测试相关
chore: 构建/工具相关
```

### 示例

```bash
git commit -m "feat: 添加对TypeScript的支持"
git commit -m "fix: 修复SQL注入检测误报"
git commit -m "docs: 更新README中的示例"
```

## 🐛 报告问题

请在报告问题时包含以下信息：

- 使用的操作系统和 Python 版本
- 复现问题的步骤
- 预期行为和实际行为
- 相关的代码片段或日志

## 💡 功能请求

我们很高兴听到您的新功能想法！请在 GitHub Issues 中创建一个 Feature Request 标签的问题，并详细描述：

- 您希望添加的功能
- 这个功能解决什么问题
- 可能的实现方案

---

再次感谢您的贡献！ 🎉
