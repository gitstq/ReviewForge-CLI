# 🌟 ReviewForge-CLI

<h1 align="center">
  <br>
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/GLM-5.1-orange.svg" alt="GLM">
  <br>
  基于 GLM-5.1 的终端智能代码审查引擎
  <br>
  Terminal AI Code Review Engine powered by GLM-5.1
</h1>

<p align="center">
  <strong>🎯 零依赖 | 🌐 多语言支持 | 🔒 安全优先 | 🎨 精美TUI</strong>
</p>

---

## 🎉 项目介绍

**ReviewForge-CLI** 是一款专为开发者设计的终端智能代码审查工具，基于国产大模型 **GLM-5.1** 提供 AI 驱动的代码审查能力。

### 🔥 核心亮点

- **🤖 AI 智能审查** - 利用 GLM-5.1 大模型进行深度代码分析
- **🔓 零依赖设计** - 仅使用 Python 标准库，无额外依赖
- **🎨 精美 TUI** - 现代化终端界面，色彩丰富
- **🌐 多语言支持** - 支持 30+ 编程语言
- **💾 离线可用** - 内置规则引擎，无网络也能审查
- **📊 详细报告** - 生成结构化审查报告

### 💡 灵感来源

在日常开发中，代码审查是保证代码质量的重要环节。然而，传统的代码审查工具往往：
- 配置复杂，学习成本高
- 需要联网才能使用
- 界面老旧，体验不佳

**ReviewForge-CLI** 致力于解决这些问题，提供一款轻量、快速、美观的终端代码审查工具。

---

## ✨ 核心特性

### 🚀 智能审查能力

| 特性 | 描述 |
|------|------|
| 🔍 **代码风格检查** | 自动检测代码风格问题，遵循最佳实践 |
| 🛡️ **安全漏洞检测** | 识别硬编码密码、SQL注入、eval使用等安全隐患 |
| ⚡ **性能优化建议** | 发现潜在的性能瓶颈和改进建议 |
| 🐛 **Bug 预防** | 识别可能的代码缺陷和逻辑错误 |
| 💡 **最佳实践推荐** | 提供现代编程范式的改进建议 |

### 🎯 支持的语言

```
Python, JavaScript, TypeScript, Java, C/C++, Go, Rust, Ruby,
PHP, Swift, Kotlin, Scala, C#, Vue, Svelte, SQL, Bash, ...
```

### 📋 审查问题严重程度

| 等级 | 图标 | 颜色 | 说明 |
|------|------|------|------|
| 🔴 Error | 错误 | 红色 | 必须修复的安全问题或bug |
| 🟡 Warning | 警告 | 黄色 | 需要关注的潜在问题 |
| 💡 Suggestion | 建议 | 青色 | 改进代码质量的建议 |
| ℹ️ Info | 信息 | 蓝色 | 提示性的代码信息 |

---

## 🚀 快速开始

### 📥 安装

```bash
# 方式一：克隆仓库
git clone https://github.com/gitstq/ReviewForge-CLI.git
cd ReviewForge-CLI

# 方式二：直接下载
curl -O https://raw.githubusercontent.com/gitstq/ReviewForge-CLI/main/reviewforge.py

# 添加执行权限
chmod +x reviewforge.py
```

### 🔧 环境要求

- Python 3.8+
- Git
- GLM API Key（可选，用于AI增强审查）

### 🎮 基本用法

```bash
# 1. 进入你的Git仓库
cd your-project

# 2. 添加并提交代码变更
git add .

# 3. 运行代码审查
python reviewforge.py

# 审查暂存区的变更
python reviewforge.py --staged

# 4. 查看审查结果
```

### ⚙️ 配置 GLM API

```bash
# 方式一：设置环境变量
export GLM_API_KEY="your-api-key-here"

# 方式二：命令行指定
python reviewforge.py --api-key "your-api-key-here"
```

> 💡 获取 GLM API Key: [智谱AI开放平台](https://open.bigmodel.cn/)

### 📊 生成报告

```bash
# 生成 JSON 格式的审查报告
python reviewforge.py -o report.json

# 报告示例
cat report.json
```

---

## 📖 详细使用指南

### 🎛️ 命令行参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `-p, --path` | Git仓库路径 | `reviewforge.py -p ./myproject` |
| `-s, --staged` | 审查暂存区变更 | `reviewforge.py --staged` |
| `-o, --output` | 输出报告文件 | `reviewforge.py -o report.json` |
| `--api-key` | GLM API密钥 | `reviewforge.py --api-key xxx` |
| `-v, --version` | 显示版本 | `reviewforge.py -v` |

### 💡 典型使用场景

#### 场景一：日常代码审查

```bash
# 在提交代码前进行审查
git add your_file.py
python reviewforge.py --staged
```

#### 场景二：CI/CD 集成

```bash
# 在CI流水线中运行
python reviewforge.py -o ci_report.json

# 检查是否有错误
if [ $? -eq 0 ]; then
  echo "代码审查通过"
else
  echo "代码审查发现问题"
fi
```

#### 场景三：批量审查多个仓库

```bash
# 编写脚本批量审查
for repo in repo1 repo2 repo3; do
  cd $repo
  python ../reviewforge.py -o ${repo}_report.json
  cd ..
done
```

### 🔍 审查规则说明

#### 安全规则

| 规则 | 说明 | 严重程度 |
|------|------|----------|
| `SEC-HARDCODED-PWD` | 硬编码密码/密钥 | 🔴 Error |
| `SEC-SQL-INJECTION` | SQL注入风险 | 🔴 Error |
| `SEC-EVAL-USAGE` | 使用eval() | 🔴 Error |

#### 代码质量规则

| 规则 | 说明 | 严重程度 |
|------|------|----------|
| `STYLE-LONG-LINE` | 代码行过长 | 💡 Suggestion |
| `STYLE-LONG-FUNC` | 函数过长 | 🟡 Warning |
| `PRACTICE-DEBUG-PRINT` | 调试用print | ℹ️ Info |
| `PRACTICE-TODO` | 未完成的TODO | ℹ️ Info |

---

## 🏗️ 项目结构

```
ReviewForge-CLI/
├── reviewforge.py      # 🎯 主程序入口
├── requirements.txt    # 📦 依赖文件（可选）
├── .gitignore          # 🚫 Git忽略文件
├── LICENSE             # 📄 MIT开源协议
├── README.md           # 📚 项目文档
├── tests/              # 🧪 测试目录
│   └── test_reviewforge.py
└── docs/               # 📖 文档目录
```

---

## 💡 设计思路

### 🎨 设计理念

1. **零依赖优先** - 优先使用Python标准库，降低使用门槛
2. **离线可用** - 规则审查完全离线可用，不影响基本功能
3. **渐进增强** - 有API Key时启用AI增强审查，无Key时使用规则审查
4. **美观易用** - 现代化TUI设计，色彩丰富，层次清晰

### 🔧 技术选型

| 组件 | 选型 | 原因 |
|------|------|------|
| 核心语言 | Python 3.8+ | 生态丰富，易于分发 |
| 界面设计 | ANSI颜色 | 无需额外依赖，终端原生支持 |
| AI模型 | GLM-5.1 | 国产大模型，效果优秀 |
| 代码解析 | 正则表达式 | 轻量高效，无需解析器 |

### 🚀 后续迭代计划

- [ ] 支持更多编程语言的语法解析
- [ ] 增加自定义规则配置
- [ ] 支持 GitHub/GitLab PR 评论
- [ ] 增加 IDE 插件支持
- [ ] 支持批量审查整个仓库
- [ ] 增加团队协作功能

---

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. **Fork** 本仓库
2. **创建分支** (`git checkout -b feature/amazing-feature`)
3. **提交更改** (`git commit -m 'feat: add amazing feature'`)
4. **推送分支** (`git push origin feature/amazing-feature`)
5. **创建 Pull Request**

### 📝 提交规范

请使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
feat: 新功能
fix: 修复问题
docs: 文档更新
refactor: 代码重构
test: 测试相关
chore: 构建/工具相关
```

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

## 🙏 致谢

- [智谱AI](https://www.zhipuai.cn/) - 提供 GLM-5.1 大模型
- 所有开源贡献者

---

<h3 align="center">
  ⭐ 如果这个项目对你有帮助，请给个 Star！
</h3>
