# 🌟 ReviewForge-CLI

<h1 align="center">
  <br>
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/GLM-5.1-orange.svg" alt="GLM">
  <br>
  Terminal AI Code Review Engine powered by GLM-5.1
</h1>

<p align="center">
  <strong>🎯 Zero Dependencies | 🌐 Multi-Language | 🔒 Security First | 🎨 Beautiful TUI</strong>
</p>

---

## 🎉 Introduction

**ReviewForge-CLI** is a terminal-based intelligent code review tool designed for developers, powered by the domestic large language model **GLM-5.1**.

### 🔥 Key Highlights

- **🤖 AI-Powered Review** - Deep code analysis with GLM-5.1
- **🔓 Zero Dependencies** - Uses only Python standard library
- **🎨 Beautiful TUI** - Modern terminal interface with rich colors
- **🌐 Multi-Language Support** - Supports 30+ programming languages
- **💾 Offline Available** - Built-in rule engine for offline review
- **📊 Detailed Reports** - Generate structured review reports

### 💡 Inspiration

Code review is crucial for maintaining code quality. Traditional code review tools often have:
- Complex configuration, high learning curve
- Require internet connection
- Outdated interfaces, poor user experience

**ReviewForge-CLI** solves these problems with a lightweight, fast, and beautiful terminal code review tool.

---

## ✨ Features

### 🚀 Smart Review Capabilities

| Feature | Description |
|---------|-------------|
| 🔍 **Code Style Check** | Auto-detect style issues, follow best practices |
| 🛡️ **Security Vulnerability Detection** | Identify hardcoded passwords, SQL injection, eval usage |
| ⚡ **Performance Optimization** | Find potential bottlenecks and improvement suggestions |
| 🐛 **Bug Prevention** | Identify possible code defects and logic errors |
| 💡 **Best Practice Recommendations** | Provide modern programming paradigm suggestions |

### 🎯 Supported Languages

```
Python, JavaScript, TypeScript, Java, C/C++, Go, Rust, Ruby,
PHP, Swift, Kotlin, Scala, C#, Vue, Svelte, SQL, Bash, ...
```

### 📋 Issue Severity Levels

| Level | Icon | Color | Description |
|-------|------|-------|-------------|
| 🔴 Error | Error | Red | Must-fix security issues or bugs |
| 🟡 Warning | Warning | Yellow | Potential issues that need attention |
| 💡 Suggestion | Suggestion | Cyan | Suggestions for code quality improvement |
| ℹ️ Info | Info | Blue | Informational code hints |

---

## 🚀 Quick Start

### 📥 Installation

```bash
# Method 1: Clone repository
git clone https://github.com/gitstq/ReviewForge-CLI.git
cd ReviewForge-CLI

# Method 2: Direct download
curl -O https://raw.githubusercontent.com/gitstq/ReviewForge-CLI/main/reviewforge.py

# Add execute permission
chmod +x reviewforge.py
```

### 🔧 Requirements

- Python 3.8+
- Git
- GLM API Key (optional, for AI-enhanced review)

### 🎮 Basic Usage

```bash
# 1. Go to your Git repository
cd your-project

# 2. Add and stage your code changes
git add .

# 3. Run code review
python reviewforge.py

# Review staged changes
python reviewforge.py --staged

# 4. View review results
```

### ⚙️ Configure GLM API

```bash
# Method 1: Set environment variable
export GLM_API_KEY="your-api-key-here"

# Method 2: Command line argument
python reviewforge.py --api-key "your-api-key-here"
```

> 💡 Get GLM API Key: [Zhipu AI Open Platform](https://open.bigmodel.cn/)

### 📊 Generate Reports

```bash
# Generate JSON format review report
python reviewforge.py -o report.json

# Example report
cat report.json
```

---

## 📖 Detailed Usage Guide

### 🎛️ Command Line Arguments

| Argument | Description | Example |
|----------|-------------|---------|
| `-p, --path` | Git repository path | `reviewforge.py -p ./myproject` |
| `-s, --staged` | Review staged changes | `reviewforge.py --staged` |
| `-o, --output` | Output report file | `reviewforge.py -o report.json` |
| `--api-key` | GLM API key | `reviewforge.py --api-key xxx` |
| `-v, --version` | Show version | `reviewforge.py -v` |

### 💡 Typical Use Cases

#### Scenario 1: Daily Code Review

```bash
# Review before committing code
git add your_file.py
python reviewforge.py --staged
```

#### Scenario 2: CI/CD Integration

```bash
# Run in CI pipeline
python reviewforge.py -o ci_report.json

# Check for errors
if [ $? -eq 0 ]; then
  echo "Code review passed"
else
  echo "Code review found issues"
fi
```

#### Scenario 3: Batch Review Multiple Repositories

```bash
# Write script for batch review
for repo in repo1 repo2 repo3; do
  cd $repo
  python ../reviewforge.py -o ${repo}_report.json
  cd ..
done
```

### 🔍 Review Rules Explained

#### Security Rules

| Rule | Description | Severity |
|------|-------------|----------|
| `SEC-HARDCODED-PWD` | Hardcoded password/key | 🔴 Error |
| `SEC-SQL-INJECTION` | SQL injection risk | 🔴 Error |
| `SEC-EVAL-USAGE` | Using eval() | 🔴 Error |

#### Code Quality Rules

| Rule | Description | Severity |
|------|-------------|----------|
| `STYLE-LONG-LINE` | Line too long | 💡 Suggestion |
| `STYLE-LONG-FUNC` | Function too long | 🟡 Warning |
| `PRACTICE-DEBUG-PRINT` | Debug print statement | ℹ️ Info |
| `PRACTICE-TODO` | Incomplete TODO | ℹ️ Info |

---

## 🏗️ Project Structure

```
ReviewForge-CLI/
├── reviewforge.py      # 🎯 Main entry point
├── requirements.txt    # 📦 Requirements (optional)
├── .gitignore          # 🚫 Git ignore file
├── LICENSE             # 📄 MIT License
├── README.md           # 📚 Project documentation
├── tests/              # 🧪 Test directory
│   └── test_reviewforge.py
└── docs/               # 📖 Documentation directory
```

---

## 💡 Design Philosophy

### 🎨 Design Principles

1. **Zero Dependencies First** - Use Python standard library to reduce barriers
2. **Offline Available** - Rule-based review works completely offline
3. **Progressive Enhancement** - Enable AI-enhanced review with API key, fall back to rules without
4. **Beautiful & Usable** - Modern TUI design, rich colors, clear hierarchy

### 🔧 Tech Stack

| Component | Choice | Reason |
|-----------|--------|--------|
| Core Language | Python 3.8+ | Rich ecosystem, easy distribution |
| UI Design | ANSI Colors | No extra dependencies, terminal-native |
| AI Model | GLM-5.1 | Excellent domestic LLM |
| Code Parsing | Regex | Lightweight and efficient |

### 🚀 Roadmap

- [ ] Support more programming languages
- [ ] Add custom rule configuration
- [ ] Support GitHub/GitLab PR comments
- [ ] Add IDE plugin support
- [ ] Support batch review for entire repository
- [ ] Add team collaboration features

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork** this repository
2. **Create** your feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'feat: add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Create** a Pull Request

### 📝 Commit Convention

Please use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: new feature
fix: bug fix
docs: documentation updates
refactor: code refactoring
test: test related
chore: build/tool related
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- [Zhipu AI](https://www.zhipuai.cn/) - For providing GLM-5.1 LLM
- All open source contributors

---

<h3 align="center">
  ⭐ If this project is helpful to you, please give it a Star!
</h3>
