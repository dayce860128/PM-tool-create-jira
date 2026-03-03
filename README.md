# 🎫 Jira Create Tool

[English](./README.en.md) | 繁體中文

MPM 專用 Jira 自動化建立工具，整合 AI Agent 引導產出符合產品標準的 User Story，並自動呼叫 API 建立票卷。

## 功能

- **互動式 User Story 引導**：透過 AI Agent（`story skill.md`）逐步收集資訊，產出標準格式的 User Story
- **自動建立 Jira 票卷**：確認內容後執行 Python 腳本，直接 call Jira REST API 建立
- **PDF 解析**：支援從 PDF 文件提取文字，方便餵給 AI 作為背景資料
- **多專案切換**：透過 `.env` 設定常用 Project Key 清單，執行時快速選擇

## 專案結構

```
jira-create-tool/
├── scripts/
│   ├── jira_create.py   # Jira 票卷建立腳本（支援 CLI 參數與互動模式）
│   └── read_pdf.py      # PDF 文字提取工具
├── story skill.md       # Gemini Agent skill 定義（User Story 引導流程）
├── .env                 # 環境變數設定（不含入版控）
├── .gitignore
└── README.md
```

## 環境設定

複製 `.env.example` 並填入你的設定（或直接建立 `.env`）：

```env
JIRA_BASE_URL=https://your-jira.example.com
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your_api_token_here
JIRA_ISSUE_TYPE=Story

# 常用專案 Key，用逗號隔開
MY_PROJECT_LIST=PROJECT_A,PROJECT_B,PROJECT_C
```

> **注意**：`.env` 已加入 `.gitignore`，請勿直接 commit 含有 token 的 `.env`。

## 安裝依賴

```bash
pip install pdfplumber
```

## 使用方式

### 方式一：透過 AI Agent（推薦）

在 Gemini 或支援 skill 的 AI 工具中載入 `story skill.md`，直接用自然語言描述需求，Agent 會引導你完成 User Story 並自動建立票卷。

### 方式二：直接執行腳本

**互動模式**（逐步輸入）：

```bash
python3 scripts/jira_create.py
```

**CLI 參數模式**（適合 Agent 自動呼叫）：

```bash
python3 scripts/jira_create.py \
  --project "QTSFLST0" \
  --summary "票卷標題" \
  --description "詳細描述內容"
```

### PDF 解析

```bash
python3 scripts/read_pdf.py path/to/file.pdf
```

提取結果會印出至 terminal，並自動存成同名 `_content.txt` 檔。

## User Story 標準格式

```markdown
## {Story Title}

### Story
身為 {角色}，我希望 {目標功能}，以便於 {價值／效益}。

### Background
{背景說明、問題陳述、現況描述}

### Requirement
- {需求項目}

### Acceptance Criteria
- {驗收標準}（使用純列點，不使用 checkbox）
```

## 注意事項

- MPM 欄位（`customfield_13717`）會根據 API Token 身份自動填入，無需手動輸入
- Jira Description 不支援 Markdown checkbox，請使用 `- ` 列點格式
- 技術術語（Storage Pool、Snapshot、API 等）保留英文
