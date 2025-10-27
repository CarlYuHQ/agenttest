# 智能聊天后端系统

## 项目概述

这是一个基于FastAPI构建的智能聊天后端系统，提供智能对话和文档处理功能。系统采用模块化设计，各个组件职责清晰，便于维护和扩展。

## 功能特性

- **智能聊天**: 支持多轮对话，具备上下文记忆能力
- **文档处理**: 支持PDF和Word文档上传，自动生成内容总结
- **多模型支持**: 可配置不同的LLM服务提供商
- **对话历史管理**: 自动维护对话上下文和用户信息
- **日志记录**: 完整的对话日志记录功能

## 项目结构

backend/ 
├── main.py # 主应用入口，API路由定义 
├── chat_service.py # 聊天服务层，协调各组件 
├── main_agent.py # 主智能体，核心对话逻辑 
├── llm.py # LLM服务封装 
├── conversation.py # 对话历史管理 
├── config.py # 配置管理 
├── prompts/ # 提示词模板目录 │ 
├── reply.txt # 主要回复提示词 │ 
└── ... # 其他角色提示词 ├
── save/ # 数据存储目录 │ 
├── log/ # 对话日志 │ 
└── me.txt # 用户个人信息 
└── test/ # 测试文件



## 核心组件逻辑关系

### 1. 应用入口层 (main.py)
**职责**: API路由定义、请求处理、文件上传处理

**核心类/函数**:
- `FastAPI app`: 主应用实例
- `ChatRequest`: 聊天请求数据模型
- `chat()`: 聊天接口处理函数
- `upload_file()`: 文件上传接口处理函数

**依赖关系**: 依赖`ChatService`处理业务逻辑

### 2. 服务协调层 (chat_service.py)
**职责**: 协调各个组件，提供统一的聊天服务接口

**核心类**:
- `ChatService`: 聊天服务主类

**初始化流程**:
1. 创建`LLMService`实例（LLM服务）
2. 创建`ConversationHistory`实例（对话历史）
3. 创建`MainAgent`实例（主智能体）

**方法**:
- `generate_reply()`: 生成回复的入口方法

### 3. 核心逻辑层 (main_agent.py)
**职责**: 处理核心对话逻辑，管理对话历史和用户信息

**核心类**:
- `MainAgent`: 主智能体类

**主要功能**:
- 对话历史管理
- 提示词模板构建
- LLM调用和回复生成
- 用户信息管理
- 对话日志记录

**工作流程**:
1. 接收用户消息 → 记录日志
2. 检索相关记忆 → 构建提示词
3. 调用LLM生成回复 → 处理回复内容
4. 更新对话历史 → 记录助理回复

### 4. 数据访问层
**LLM服务 (llm.py)**:
- 封装LLM API调用
- 处理请求和响应格式

**对话历史 (conversation.py)**:
- 管理多轮对话上下文
- 提供记忆检索功能

**配置管理 (config.py)**:
- 集中管理应用配置
- 提供配置项验证

## 数据流向

### 聊天请求流程:
用户请求 → main.py(API路由) → ChatService → MainAgent → LLMService → 返回回复


plainText

### 文件上传流程:
文件上传 → main.py(文件处理) → 文本提取 → MainAgent → LLM总结 → 返回总结


plainText

## 配置说明

### 主要配置项 (config.py):
- `LLM_API_URL`: LLM服务地址 (默认: "https://openrouter.ai/api/v1")
- `LLM_MODEL`: 模型名称 (默认: "deepseek/deepseek-r1:free")
- `MAX_TURNS`: 最大对话轮数 (默认: 20)

## 快速开始

### 环境要求
- Python 3.10+
- 依赖包: fastapi, uvicorn, python-docx, PyPDF2, requests

### 安装依赖
```bash
pip install fastapi uvicorn python-docx PyPDF2 requests
```

### 启动服务
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### API接口

#### 1. 聊天接口
```http
POST /api/chat
Content-Type: application/json

{
    "message": "你好",
    "session_id": "user123"
}
```

#### 2. 文件上传接口
```http
POST /api/upload
Content-Type: multipart/form-data

文件字段: file (支持.pdf, .doc, .docx格式)
```

## 扩展开发

### 添加新角色
1. 在`prompts/`目录创建角色提示词文件
2. 修改`MainAgent`的提示词加载逻辑

### 添加新功能
1. 在`main.py`添加新的API路由
2. 在相应服务层实现业务逻辑
3. 更新配置和依赖管理

## 故障排除

### 常见问题
1. **端口占用**: 使用`lsof -i :8000`查看占用进程
2. **依赖错误**: 确保安装正确的python-docx包
3. **API密钥**: 配置正确的LLM服务API密钥

### 日志查看
对话日志保存在`save/log/`目录，按日期分文件存储。