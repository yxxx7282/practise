import os

from openai import OpenAI

# 创建客户端：指向智谱的接口地址
# Key 从环境变量 ZHIPU_API_KEY 读取，绝不写死在代码里（防泄漏）
client = OpenAI(
    api_key=os.environ.get("ZHIPU_API_KEY", ""),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

if not client.api_key:
    print("错误：未设置环境变量 ZHIPU_API_KEY，请先配置后再运行")
    raise SystemExit(1)

# messages 是对话历史列表，这就是模型的"记忆"
messages = [
    {"role": "system", "content": "你是一个有帮助的中文助手，回答简洁。"},
]

print("开始对话，输入 q 退出")
while True:
    # 1. 读入你输入的话，追加到历史里
    user_input = input("\n你: ")
    if user_input.strip().lower() == "q":
        break
    messages.append({"role": "user", "content": user_input})

    # 2. 把完整历史发给模型
    resp = client.chat.completions.create(
        model="glm-5.3-flash",
        messages=messages,
    )

    # 3. 取出回复并打印
    reply = resp.choices[0].message.content
    print("AI:", reply)

    # 4. 关键一步：把回复也追加回历史，下一轮模型才知道自己说过什么
    messages.append({"role": "assistant", "content": reply})
