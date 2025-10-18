import requests
import json
import os
from dotenv import load_dotenv, find_dotenv

# .envファイルをプロジェクトルートまで探索し、環境変数として読み込む
load_dotenv(find_dotenv())

# 必須の環境変数（OPENAI_API_KEY）が設定されているか確認。なければエラーを出す
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError(
        "OPENAI_API_KEY が見つかりません。.env に OPENAI_API_KEY=... を設定してください。"
    )

response = requests.get(
  url="https://openrouter.ai/api/v1/key",
  headers={
    "Authorization": f"Bearer {os.getenv("OPENAI_API_KEY")}"
  }
)

print(json.dumps(response.json(), indent=2))
