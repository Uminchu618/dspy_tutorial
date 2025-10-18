
# dspyライブラリと必要なモジュールをインポート
import dspy
import os
from dotenv import load_dotenv, find_dotenv

# .envファイルをプロジェクトルートまで探索し、環境変数として読み込む
load_dotenv(find_dotenv())

# 必須の環境変数（OPENAI_API_KEY）が設定されているか確認。なければエラーを出す
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError(
        "OPENAI_API_KEY が見つかりません。.env に OPENAI_API_KEY=... を設定してください。"
    )

# LLM（大規模言語モデル）をOpenRouterのDeepSeekに設定
dspy.settings.configure(
    lm=dspy.LM(
        "openai/deepseek/deepseek-chat-v3-0324:free",
        base_url="https://openrouter.ai/api/v1",
    )
)

# 質問応答のためのSignature（入出力定義）を作成
class QA(dspy.Signature):
    question: str = dspy.InputField()  # ユーザーからの質問
    history: dspy.History = dspy.InputField()  # 会話履歴
    answer: str = dspy.OutputField()  # モデルの回答

# Predictオブジェクトを生成（QAのSignatureを利用）
predict = dspy.Predict(QA)
# 会話履歴を初期化
history = dspy.History(messages=[])

# 対話ループ開始
while True:
    # ユーザーから質問を受け付ける。'finish'で終了
    question = input("Type your question, end conversation by typing 'finish': ")
    if question == "finish":
        break
    # モデルに質問と履歴を渡して回答を得る
    outputs = predict(question=question, history=history)
    # 回答を表示
    print(f"\n{outputs.answer}\n")
    # 履歴に質問と回答を追加
    history.messages.append({"question": question, **outputs})

# 会話履歴を可視化（デバッグ・確認用）
dspy.inspect_history()