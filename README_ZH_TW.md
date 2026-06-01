# 🌟 ReviewForge-CLI

<h1 align="center">
  <br>
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/GLM-5.1-orange.svg" alt="GLM">
  <br>
  基於 GLM-5.1 的終端智能代碼審查引擎
  <br>
  Terminal AI Code Review Engine powered by GLM-5.1
</h1>

<p align="center">
  <strong>🎯 零依賴 | 🌐 多語言支援 | 🔒 安全優先 | 🎨 精美 TUI</strong>
</p>

---

## 🎉 專案介紹

**ReviewForge-CLI** 是一款專為開發者設計的終端智能代碼審查工具，基於國產大模型 **GLM-5.1** 提供 AI 驅動的代碼審查能力。

### 🔥 核心亮點

- **🤖 AI 智能審查** - 利用 GLM-5.1 大模型進行深度代碼分析
- **🔓 零依賴設計** - 僅使用 Python 標準庫，無額外依賴
- **🎨 精美 TUI** - 現代化終端介面，色彩豐富
- **🌐 多語言支援** - 支援 30+ 程式語言
- **💾 離線可用** - 內建規則引擎，無網路也能審查
- **📊 詳細報告** - 生成結構化審查報告

### 💡 靈感來源

在日常開發中，代碼審查是保證代碼品質的重要環節。然而，傳統的代碼審查工具往往：
- 配置複雜，學習成本高
- 需要聯網才能使用
- 介面老舊，體驗不佳

**ReviewForge-CLI** 致力於解決這些問題，提供一款輕量、快速、美觀的終端代碼審查工具。

---

## ✨ 核心功能

### 🚀 智能審查能力

| 功能 | 描述 |
|------|------|
| 🔍 **代碼風格檢查** | 自動檢測代碼風格問題，遵循最佳實踐 |
| 🛡️ **安全漏洞檢測** | 識別硬編碼密碼、SQL注入、eval使用等安全隱患 |
| ⚡ **效能優化建議** | 發現潛在的效能瓶頸和改進建議 |
| 🐛 **Bug 預防** | 識別可能的代碼缺陷和邏輯錯誤 |
| 💡 **最佳實踐推薦** | 提供現代程式設計範式的改進建議 |

### 🎯 支援的語言

```
Python, JavaScript, TypeScript, Java, C/C++, Go, Rust, Ruby,
PHP, Swift, Kotlin, Scala, C#, Vue, Svelte, SQL, Bash, ...
```

### 📋 審查問題嚴重程度

| 等級 | 圖示 | 顏色 | 說明 |
|------|------|------|------|
| 🔴 Error | 錯誤 | 紅色 | 必須修復的安全問題或bug |
| 🟡 Warning | 警告 | 黃色 | 需要關注的潛在問題 |
| 💡 Suggestion | 建議 | 青色 | 改進代碼品質的建議 |
| ℹ️ Info | 資訊 | 藍色 | 提示性的代碼資訊 |

---

## 🚀 快速開始

### 📥 安裝

```bash
# 方式一：克隆倉庫
git clone https://github.com/gitstq/ReviewForge-CLI.git
cd ReviewForge-CLI

# 方式二：直接下載
curl -O https://raw.githubusercontent.com/gitstq/ReviewForge-CLI/main/reviewforge.py

# 添加執行權限
chmod +x reviewforge.py
```

### 🔧 環境要求

- Python 3.8+
- Git
- GLM API Key（可選，用於AI增強審查）

### 🎮 基本用法

```bash
# 1. 進入你的Git倉庫
cd your-project

# 2. 添加並暫存代碼變更
git add .

# 3. 運行代碼審查
python reviewforge.py

# 審查暫存區的變更
python reviewforge.py --staged

# 4. 查看審查結果
```

### ⚙️ 配置 GLM API

```bash
# 方式一：設定環境變數
export GLM_API_KEY="your-api-key-here"

# 方式二：命令列指定
python reviewforge.py --api-key "your-api-key-here"
```

> 💡 獲取 GLM API Key: [智譜AI開放平台](https://open.bigmodel.cn/)

### 📊 生成報告

```bash
# 生成 JSON 格式的審查報告
python reviewforge.py -o report.json

# 報告範例
cat report.json
```

---

## 📖 詳細使用指南

### 🎛️ 命令列參數

| 參數 | 說明 | 範例 |
|------|------|------|
| `-p, --path` | Git倉庫路徑 | `reviewforge.py -p ./myproject` |
| `-s, --staged` | 審查暫存區變更 | `reviewforge.py --staged` |
| `-o, --output` | 輸出報告檔案 | `reviewforge.py -o report.json` |
| `--api-key` | GLM API密鑰 | `reviewforge.py --api-key xxx` |
| `-v, --version` | 顯示版本 | `reviewforge.py -v` |

### 💡 典型使用場景

#### 場景一：日常代碼審查

```bash
# 在提交代碼前進行審查
git add your_file.py
python reviewforge.py --staged
```

#### 場景二：CI/CD 整合

```bash
# 在CI流水線中運行
python reviewforge.py -o ci_report.json

# 檢查是否有錯誤
if [ $? -eq 0 ]; then
  echo "代碼審查通過"
else
  echo "代碼審查發現問題"
fi
```

#### 場景三：批量審查多個倉庫

```bash
# 編寫腳本批量審查
for repo in repo1 repo2 repo3; do
  cd $repo
  python ../reviewforge.py -o ${repo}_report.json
  cd ..
done
```

### 🔍 審查規則說明

#### 安全規則

| 規則 | 說明 | 嚴重程度 |
|------|------|----------|
| `SEC-HARDCODED-PWD` | 硬編碼密碼/密鑰 | 🔴 Error |
| `SEC-SQL-INJECTION` | SQL注入風險 | 🔴 Error |
| `SEC-EVAL-USAGE` | 使用eval() | 🔴 Error |

#### 代碼品質規則

| 規則 | 說明 | 嚴重程度 |
|------|------|----------|
| `STYLE-LONG-LINE` | 代碼行過長 | 💡 Suggestion |
| `STYLE-LONG-FUNC` | 函數過長 | 🟡 Warning |
| `PRACTICE-DEBUG-PRINT` | 調試用print | ℹ️ Info |
| `PRACTICE-TODO` | 未完成的TODO | ℹ️ Info |

---

## 🏗️ 專案結構

```
ReviewForge-CLI/
├── reviewforge.py      # 🎯 主程式入口
├── requirements.txt    # 📦 依賴檔案（可選）
├── .gitignore          # 🚫 Git忽略檔案
├── LICENSE             # 📄 MIT開源協議
├── README.md           # 📚 專案文檔
├── README_ZH_TW.md    # 📖 繁體中文文檔
├── README_EN.md       # 📖 英文文檔
├── tests/              # 🧪 測試目錄
│   └── test_reviewforge.py
└── docs/               # 📖 文檔目錄
```

---

## 💡 設計思路

### 🎨 設計理念

1. **零依賴優先** - 優先使用Python標準庫，降低使用門檻
2. **離線可用** - 規則審查完全離線可用，不影響基本功能
3. **漸進增強** - 有API Key時啟用AI增強審查，無Key時使用規則審查
4. **美觀易用** - 現代化TUI設計，色彩豐富，層次清晰

### 🔧 技術選型

| 組件 | 選型 | 原因 |
|------|------|------|
| 核心語言 | Python 3.8+ | 生態豐富，易於分發 |
| 介面設計 | ANSI顏色 | 無需額外依賴，終端原生支援 |
| AI模型 | GLM-5.1 | 國產大模型，效果優秀 |
| 代碼解析 | 正則表達式 | 輕量高效，無需解析器 |

### 🚀 後續迭代計劃

- [ ] 支援更多程式語言語法解析
- [ ] 增加自訂規則配置
- [ ] 支援 GitHub/GitLab PR 評論
- [ ] 增加 IDE 插件支援
- [ ] 支援批量審查整個倉庫
- [ ] 增加團隊協作功能

---

## 🤝 貢獻指南

歡迎貢獻代碼！請遵循以下步驟：

1. **Fork** 本倉庫
2. **建立分支** (`git checkout -b feature/amazing-feature`)
3. **提交更改** (`git commit -m 'feat: add amazing feature'`)
4. **推送分支** (`git push origin feature/amazing-feature`)
5. **建立 Pull Request**

### 📝 提交規範

請使用 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

```
feat: 新功能
fix: 修復問題
docs: 文檔更新
refactor: 代碼重構
test: 測試相關
chore: 構建/工具相關
```

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

## 🙏 致謝

- [智譜AI](https://www.zhipuai.cn/) - 提供 GLM-5.1 大模型
- 所有開源貢獻者

---

<h3 align="center">
  ⭐ 如果這個專案對你有幫助，請給個 Star！
</h3>
