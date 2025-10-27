import requests
import os

url = "https://openrouter.ai/api/v1/chat/completions"
api_key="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"

payload = {
    "model": "deepseek/deepseek-r1:free",
    "messages": [
        {
            "role": "system",
            "content": "你是一个有用的AI助手。"
        },
        {
            "role": "user",
            "content": "你是智谱glm吗"
        }
    ],
    "temperature": 0.6,
}
headers = {
    "Authorization":f"Bearer {api_key}",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.json())