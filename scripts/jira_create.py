#!/usr/bin/env python3
import os
import json
import argparse
import urllib.request
from pathlib import Path

def load_env():
    # 保持原有的路徑邏輯，讀取根目錄下的 .env
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip()
    else:
        print(f"❌ 找不到 .env 檔案！嘗試路徑: {env_path.absolute()}")

def main():
    load_env()

    # --- 重點 1: 加入參數解析，讓 Agent 可以直接餵資料 ---
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", help="Jira 票卷標題")
    parser.add_argument("--description", help="Jira 票卷描述")
    parser.add_argument("--project", help="Jira 專案 Key (例如 AINASMOB)")
    args = parser.parse_args()

    # 1. 基本設定
    try:
        base = os.environ["JIRA_BASE_URL"].rstrip("/")
        token = os.environ["JIRA_API_TOKEN"]
        issue_type = os.environ.get("JIRA_ISSUE_TYPE", "Story")
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    except KeyError as e:
        print(f"❌ .env 缺少設定: {e}")
        return

    # 2. 自動抓取當前使用者 (用於 MPM 必填欄位)
    try:
        me_req = urllib.request.Request(f"{base}/rest/api/2/myself", headers=headers)
        with urllib.request.urlopen(me_req) as me_res:
            current_user = json.loads(me_res.read().decode('utf-8'))["name"]
    except Exception as e:
        print(f"❌ 身份驗證失敗，無法自動填寫 MPM: {e}")
        return

    # --- 重點 2: 邏輯判斷：優先使用參數，沒有參數才用 input ---
    
    # 處理 Project Key
    if args.project:
        project = args.project
    else:
        # 維持原本的選單邏輯
        project_list_str = os.environ.get("MY_PROJECT_LIST", "")
        if project_list_str:
            project_options = [p.strip() for p in project_list_str.split(",")]
            print("\n=== 請選擇 Jira 專案 ===")
            for i, p in enumerate(project_options, 1):
                print(f"[{i}] {p}")
            choice = input(f"\n請輸入編號 (1-{len(project_options)}) 或直接輸入自定義 Key: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(project_options):
                project = project_options[int(choice) - 1]
            else:
                project = choice if choice else project_options[0]
        else:
            project = input("請輸入 Project Key (例如 AINASMOB): ").strip()

    # 處理 Summary 和 Description
    summary = args.summary if args.summary else input("Summary (標題): ")
    description = args.description if args.description else input("Description (描述): ")

    if not summary:
        print("❌ 錯誤：標題不能為空！")
        return

    # 3. 準備 API 請求 (套用你測試成功的 v2 格式)
    data = {
        "fields": {
            "project": {"key": project},
            "summary": summary,
            "description": description if description else "N/A",
            "issuetype": {"name": issue_type},
            # MPM 人員選擇器格式
            "customfield_13717": {"name": current_user} 
        }
    }

    req = urllib.request.Request(
        f"{base}/rest/api/2/issue",
        data=json.dumps(data).encode('utf-8'),
        headers=headers
    )

    # 4. 執行發送
    try:
        with urllib.request.urlopen(req) as res:
            result = json.loads(res.read().decode('utf-8'))
            print(f"\n✅ 成功建立！票卷編號: {result['key']}")
            print(f"🔗 連結: {base}/browse/{result['key']}")
    except Exception as e:
        if hasattr(e, 'read'):
            print(f"❌ API 錯誤: {e.read().decode('utf-8')}")
        else:
            print(f"❌ 發生非預期錯誤: {e}")

if __name__ == "__main__":
    main()