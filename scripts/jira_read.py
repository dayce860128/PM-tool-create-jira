import os, json, urllib.request, argparse
from pathlib import Path

def load_env():
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip()

def main():
    load_env()
    parser = argparse.ArgumentParser()
    parser.add_argument("issue_key", help="Jira Issue Key (例如: AINASMOB-123)")
    args = parser.parse_args()

    base = os.environ["JIRA_BASE_URL"].rstrip("/")
    token = os.environ["JIRA_API_TOKEN"]
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}

    # 抓取 Issue 內容與留言
    url = f"{base}/rest/api/2/issue/{args.issue_key}?expand=comments"
    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req) as res:
            data = json.loads(res.read().decode())
            fields = data.get("fields", {})
            
            # 整理輸出的內容給 AI 看
            result = {
                "Key": data.get("key"),
                "Summary": fields.get("summary"),
                "Description": fields.get("description"),
                "Comments": [c.get("body") for c in fields.get("comment", {}).get("comments", [])]
            }
            print(json.dumps(result, indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"❌ 讀取失敗: {e}")

if __name__ == "__main__":
    main()