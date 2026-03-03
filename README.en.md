# 🎫 Jira Create Tool

English | [繁體中文](./README.md)

An automation tool for creating Jira tickets, designed for MPMs. Integrates with an AI Agent to guide structured User Story creation and automatically call the Jira REST API to create tickets.

## Features

- **AI-guided User Story creation** via `story skill.md` — interactively collects requirements and outputs QNAP-standard formatted stories
- **Automated Jira ticket creation** — confirms content then calls Jira REST API directly
- **PDF text extraction** — extracts text from PDFs as background material for the AI
- **Multi-project support** — configure a list of project keys in `.env` for quick selection at runtime

## Project Structure

```
jira-create-tool/
├── scripts/
│   ├── jira_create.py   # Jira ticket creation script (CLI args + interactive mode)
│   └── read_pdf.py      # PDF text extraction utility
├── story skill.md       # Gemini Agent skill definition (User Story guidance flow)
├── .env                 # Environment variables (excluded from version control)
├── .gitignore
├── README.md            # Chinese documentation
└── README.en.md         # English documentation (this file)
```

## Setup

Create a `.env` file in the project root:

```env
JIRA_BASE_URL=https://your-jira.example.com
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your_api_token_here
JIRA_ISSUE_TYPE=Story

# Comma-separated list of project keys
MY_PROJECT_LIST=PROJECT_A,PROJECT_B,PROJECT_C
```

> **Note**: `.env` is included in `.gitignore`. Never commit your token.

## Installation

```bash
pip install pdfplumber
```

## Usage

### Option 1: Via AI Agent (recommended)

Load `story skill.md` in Gemini or a compatible AI tool. Describe your feature in natural language — the Agent will guide you through the User Story and create the Jira ticket automatically.

### Option 2: Run scripts directly

**Interactive mode:**

```bash
python3 scripts/jira_create.py
```

**CLI mode** (used by Agent):

```bash
python3 scripts/jira_create.py \
  --project "QTSFLST0" \
  --summary "Ticket title" \
  --description "Detailed description"
```

### PDF Extraction

```bash
python3 scripts/read_pdf.py path/to/file.pdf
```

Extracted text is printed to terminal and saved as `<filename>_content.txt`.

## User Story Format

```markdown
## {Story Title}

### Story
As a {role}, I want {feature}, so that {value/benefit}.

### Background
{Context, problem statement, current situation}

### Requirement
- {Requirement item}

### Acceptance Criteria
- {Criteria item} (plain bullet points, no checkboxes)
```

## Notes

- The MPM custom field (`customfield_13717`) is auto-filled based on the API token identity
- Jira does not support Markdown checkboxes — use `- ` bullet points only
- Keep technical terms (Storage Pool, Snapshot, API, etc.) in English
