# File Station AI Agent — Google Stitch Prompts

以下 15 個 prompt 可直接貼入 [Google Stitch](https://stitch.withgoogle.com) 生成 wireframe。

---

## 情境 1：AI 檔案自動分類與標籤

```
Design a mobile chat interface for a NAS file manager AI assistant called "File Station AI". The AI has scanned 87 files and presents classification results. Show an AI message bubble saying "I scanned 87 files and suggest organizing them into these categories:". Below the message, display 4 folder group cards in a list:
- 📁 "客戶A / 合約" → 12 files
- 📁 "客戶A / 報告" → 8 files
- 📁 "客戶B / 提案" → 15 files
- 📁 "內部 / 會議紀錄" → 23 files
At the bottom of the response, show 3 action buttons in a row: "Preview Details", "Execute Classification", "Adjust Rules". Include a text input bar at the very bottom with a send button. Use Material Design 3 style, clean and modern.
```

---

## 情境 2：AI 檔案摘要

```
Design a mobile chat interface for an AI file assistant. The AI has generated summaries for documents. Show 2 file summary cards stacked vertically. Each card contains: a PDF/document icon, filename (e.g. "NDA_Client_B.pdf"), a 2-line AI-generated summary in a slightly indented gray text block (e.g. "This is an NDA with Client B. Clause 3 has strict restrictions. Valid until 2026/12/31. Penalty cap: $5M."), and two small text buttons "Open File" and "Copy Summary". At the bottom show a text input bar. Use Material Design 3 style.
```

---

## 情境 3：AI 語意搜尋

```
Design a mobile search results screen for a NAS file manager AI assistant. The user searched "last year's final contract PDF for Client A". Show 3 file result cards in a list. Each card has: a file type icon (PDF), filename, file path in smaller gray text, last modified date, and two action buttons "Open" and "Share". The first result has a star badge labeled "Most Relevant". Include a search bar at the top with the query text visible. Use Material Design 3 style, clean layout.
```

---

## 情境 4：檔案記憶回放

```
Design a mobile chat interface showing an AI file timeline feature. The AI responds to "What were the important files in 2022?". Show a card titled "2022 Important Files TOP 5 (by access frequency)" with a numbered list:
1. 📄 product_spec_v2.1.docx — accessed 342 times
2. 📄 annual_budget_2022.xlsx — accessed by 8 departments
3. 📄 client_A_contract.pdf — signed in June
4. 📄 org_restructure_notice.pdf — company-wide
5. 📄 ISO_certification.pdf — audit document
At the bottom show two buttons: "Browse 2022 File Snapshot" and "Export List". Use Material Design 3 style with a timeline visual element.
```

---

## 情境 5：公司記憶體層 — 追溯脈絡

```
Design a mobile chat interface showing a document evolution timeline. The AI traces the history of a file called "Product_Spec_v3.docx". Show a vertical timeline with 3 nodes connected by lines:
- Node 1 (2024/03): "v1 — Initial draft by PM" with a linked file "kickoff_meeting_0301.pdf"
- Node 2 (2024/06): "v2 — Thermal spec adjusted per client feedback" with 2 linked files
- Node 3 (2024/09): "v3 — Final version, review passed" with 1 linked file
Each linked file is shown as a small chip with a paperclip icon. At the bottom show a button "View All Related Files". Use Material Design 3 style, clean vertical timeline layout.
```

---

## 情境 6：新人推薦

```
Design a mobile chat interface where AI recommends must-read files for new employees. Show the AI response with 2 category sections:
Section 1: "📚 Company Policies (3 files)" with 3 file items listed (employee handbook, leave policy, security policy)
Section 2: "📚 Product Knowledge (4 files)" with 4 file items listed (product overview, NAS guide, competitor analysis, FAQ)
Each file item shows a document icon and filename. At the bottom show two buttons: "Add All to Reading List" and "Remind Me Later". Use Material Design 3 style.
```

---

## 情境 7：跨格式理解

```
Design a mobile chat interface where AI has analyzed 12 files of mixed formats (3 videos, 5 photos, 4 documents) and generated a consolidated summary. Show:
1. A header chip "Analyzed: 3 videos · 5 photos · 4 documents"
2. A summary card titled "Exhibition Concept Summary" with 3 lines of synthesized text about a tech-nature themed exhibition
3. A "Key Moments" section showing 2 video timestamps with brief descriptions
4. Three action buttons at bottom: "Export as PDF", "Share with Team", "Edit"
Use Material Design 3 style, clean and professional.
```

---

## 情境 8：AI 問答式檔案助理

```
Design a mobile chat interface for an AI file Q&A assistant. The user asked "How many NDAs do we have? Which one has the largest amount?". The AI responds with:
1. A highlighted top result card: "NDA_Client_C_2025.pdf" with a money icon, showing "Penalty cap: $10M", signing date, and validity period, with an "Open File" button
2. Below it, a compact list titled "Other NDAs:" showing 5 more items with filename and penalty amount each in one line
3. Two action buttons: "Export List" and "Sort by Expiry Date"
Use Material Design 3 style.
```

---

## 情境 9：AI 使用行為分析

```
Design a mobile chat interface showing AI file usage analysis results. The AI categorizes unused-but-valuable files into 3 risk levels:
1. "⚠️ Recommend Keep" (yellow section) — 2 files with legal/contract content, showing months since last access
2. "💡 Recommend Archive" (blue section) — 2 historical reference files
3. "🗑 Recommend Clean" (gray section) — 2 duplicate/outdated files
Each file shows an icon, filename, and reason. At the bottom show 3 action buttons: "One-click Archive", "One-click Clean", "Keep All". Use Material Design 3 style.
```

---

## 情境 10：儲存空間分析

```
Design a mobile chat interface showing AI storage analysis. Display:
1. A bold header "Storage growth in last 60 days: +45.2 GB"
2. A horizontal stacked bar chart showing breakdown by file type: Videos 28.3GB (62.6%), Images 9.1GB (20.1%), Documents 4.8GB (10.6%), Archives 3.0GB (6.7%). Use different shades of gray for each segment with labels.
3. A tip card with lightbulb icon: "Video files are the main growth factor. Consider using Qfiling for auto-compression to save ~40% space."
4. Two buttons: "View Details" and "Set Up Qfiling Rules"
Use Material Design 3 style, clean data visualization.
```

---

## 情境 11：AI 資料風險預測

```
Design a mobile chat interface showing AI data risk scan results before file sharing. Show 3 risk level sections:
1. 🔴 "High Risk — Restrict Sharing" (red accent): 2 files containing personal data and salary info
2. 🟡 "Medium Risk — Internal Only" (yellow accent): 2 files with pricing strategy and contracts
3. 🟢 "Low Risk — Safe to Share" (green accent): 2 general files
Each file has a document icon and filename. At the bottom show 2 buttons: "Share Low-Risk Only" and "Share All (Requires Manager Approval)". Use Material Design 3 style with clear color-coded risk indicators.
```

---

## 情境 12：AI 檔案品質管理

```
Design a mobile chat interface showing AI duplicate/version detection results. Show 2 version groups:
Group 1: "Version Group — Product Spec" containing 4 file versions listed vertically with dates (v1, final, final2, really_final). The last file has a green badge "AI Identified as Latest". Show 2 buttons below: "Keep Latest Only" and "Keep All".
Group 2: "Version Group — Quote" containing 2 file versions with the newer one marked as latest. Same 2 buttons below.
Use Material Design 3 style, clean card layout with version indicators.
```

---

## 情境 13：AI 偵測人為失誤

```
Design a mobile chat interface showing AI file error detection results. Show 3 sections:
1. "🔄 Duplicate Files (3 groups, can free 1.2 GB)" — list 2 duplicate pairs with equals sign between them, button "One-click Clean Duplicates"
2. "⚠️ Filename-Content Mismatch (2 files)" — show 2 files where the filename doesn't match actual content, with correct suggestion, button "Auto-fix Filenames"
3. At the bottom show 2 main buttons: "Fix All" and "Review One by One"
Use Material Design 3 style.
```

---

## 情境 14：跨部門資料整合

```
Design a mobile chat interface where AI has collected files from multiple departments into a project package. Show:
1. A card titled "Project Alpha Package (24 files total)" with 3 department sub-sections: "Product Dept (8)" with specs and wireframes, "Legal Dept (5)" with contracts and NDAs, "Marketing Dept (11)" with presentations and assets
2. A warning alert: "2 files from Legal require permission approval" listing the 2 restricted files
3. Two buttons: "Create Package (Exclude Restricted)" and "Send Permission Request Then Create"
Use Material Design 3 style, clean organized layout.
```

---

## 情境 15：自然語言管理操作

```
Design a mobile chat interface showing an AI permission change confirmation. The AI understood the user's natural language command to change a file's manager. Show a confirmation card with:
- 📄 Target file: "Product_Spec_v3.docx"
- 👤 Current manager: "John Chen"
- 👤 New manager: "Alice Wang"
- An arrow icon between the two names indicating the change direction
Two buttons at the bottom: "Confirm Change" (primary) and "Cancel" (secondary). Use Material Design 3 style, clean and simple confirmation dialog.
```
