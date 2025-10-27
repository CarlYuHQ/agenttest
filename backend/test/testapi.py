import re
import requests
from openai import OpenAI
import os


API_ENDPOINT = "https://openrouter.ai/api/v1"
API_KEY = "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"

# 初始化OpenAI客户端
client = OpenAI(
    base_url=API_ENDPOINT,
    api_key=API_KEY,
)

def generate_text(text: str) -> str:
    """生成文本摘要"""
    try:
        # 调用DeepSeek API生成摘要
        # 如果你采用了其他的站点的内容，你可能需要修改这里的 model 的内容。
        completion = client.chat.completions.create(
            model="deepseek/deepseek-r1:free",
            messages=[
                {
                    "role": "system",
                    "content": "你的名字叫刘如烟"
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            temperature=0.7,
        )
        # 返回生成的摘要内容
        return completion.choices[0].message.content
    except Exception as e:
        print(f"Error generating: {e}")
        return "Failed to generate"
def main():
    text = "什么叫做注意力机制"
    generate_result = generate_text(text)
    print(generate_result)

if __name__ == "__main__":
    main()
