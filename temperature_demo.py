import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("ZHIPU_API_KEY", ""),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

question = "给女朋友写表白作文"

for temp in (0.1, 1.8):
    print(f"----- temperature={temp} -----")
    for i in range(2):    # 同一问题同温度连问 2 次，对比稳定性
        resp = client.chat.completions.create(
            model="glm-5.3-flash",
            messages=[{"role": "user", "content": question}],
            temperature=temp,
        )
        print(f"第{i+1}次: {resp.choices[0].message.content}")
    print()
