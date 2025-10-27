#!/usr/bin/env python3
"""
最简单的测试脚本 - 测试两个POST接口
"""

import requests
import json
import tempfile
import os

# 配置
BASE_URL = "http://localhost:8000"

def test_chat():
    """测试聊天接口"""
    print("💬 测试聊天接口 /api/chat")
    
    data = {
        "message": "你好，这是一条测试消息",
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=100
        )
        
        print(f"📊 状态码: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 聊天接口测试通过")
            if 'reply' in result:
                print(f"💭 AI回复: {result['reply']}")
            else:
                print(f"📋 完整响应: {json.dumps(result, ensure_ascii=False, indent=2)}")
        else:
            print(f"❌ 聊天接口失败: {response.text}")
            
    except Exception as e:
        print(f"❌ 聊天接口异常: {e}")

def test_upload():
    """测试文件上传接口"""
    print("\n📁 测试文件上传接口 /api/upload")
    
    # 创建临时测试文件
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
        f.write("这是一个简单的测试文档内容，用于验证文件上传功能。")
        temp_file = f.name
    
    try:
        with open(temp_file, 'rb') as file:
            files = {'file': ('test.txt', file, 'text/plain')}
            
            response = requests.post(
                f"{BASE_URL}/api/upload",
                files=files,
                timeout=100
            )
        
        print(f"📊 状态码: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 文件上传接口测试通过")
            if 'summary' in result:
                print(f"📝 文档总结: {result['summary']}")
            else:
                print(f"📋 完整响应: {json.dumps(result, ensure_ascii=False, indent=2)}")
        else:
            print(f"❌ 文件上传失败: {response.text}")
            
    except Exception as e:
        print(f"❌ 文件上传异常: {e}")
    finally:
        # 清理临时文件
        if os.path.exists(temp_file):
            os.unlink(temp_file)

def main():
    """主测试函数"""
    print("=" * 50)
    print("开始测试后端接口")
    print("=" * 50)
    
    # 检查服务是否运行
    try:
        response = requests.get(f"{BASE_URL}/", timeout=20)
        print("✅ 服务正常运行")
    except:
        print("❌ 服务未运行，请先启动服务")
        return
    
    # 测试接口
    test_chat()
    test_upload()
    
    print("\n" + "=" * 50)
    print("✅ 测试完成")
    print("=" * 50)

if __name__ == "__main__":
    main()