import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("ZHIPU_API_KEY", ""),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

if not client.api_key:
    print("错误：未设置 ZHIPU_API_KEY")
    raise SystemExit(1)

resp = client.chat.completions.create(
    model="glm-5.3-flash",
    messages=[
        {"role": "system", "content": "你是一个有帮助的中文助手。"},
        {"role": "user", "content": "用 200 字介绍一下什么是 AI Agent"},
    ],
    stream=True,          # 和 chat.py 唯一的区别：这一行
)

for chunk in resp:        # 回复一段一段"流"回来，而不是一次给全
    if not chunk.choices:
        continue
    piece = chunk.choices[0].delta.content or ""
    print(piece, end="",flush=True)  # 不换行，逐段接着打
print()
