# main.py
# 
# 项目的主要入口文件，提供后端API服务
# 
# 主要功能包括：
# 1. 提供聊天接口 (/api/chat) - 处理用户聊天请求，生成回复[和语音]
# 2. 提供文档上传接口 (/api/upload) - 接收并处理用户上传的文档文件，
#    支持PDF、Word文档等格式，自动生成内容总结[和语音播报]

# 4. 支持按句子分割文本并生成对应的语音片段
# 5. 处理跨域请求，使前端能够正常访问后端API
# 
# 使用FastAPI框架构建RESTful API，通过CORS中间件解决跨域问题

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import os
import base64
import re
import tempfile

from chat_service import ChatService

from config import Config
from docx import Document
import PyPDF2

app= FastAPI()

# 配置CORS中间件，允许所有来源访问API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],#允许访问后端API的前端域名列表，例如 ["http://localhost:3000"]

#   allow_credentials=True,
# 当 allow_credentials=True 时，allow_origins 不能使用通配符 "*"，必须指定具体的前端域名 / 端口。
# 这是浏览器的安全限制 —— 如果允许携带认证信息，就不能无差别地允许所有来源访问，否则可能导致认证信息泄露。

    allow_methods=["*"],#允许访问后端API的HTTP方法列表，例如 ["GET", "POST"]
    allow_headers=["*"],#允许访问后端API的HTTP请求头列表，例如 ["Authorization", "Content-Type"]
)

class ChatRequest(BaseModel):
    message: str #用户发送的聊天消息
    session_id: Optional[str] = "default"# 会话ID，默认值为"default"

chat_service= ChatService()

# #分句辅助函数
# def split_sentences(text):
#     #按常见句末标点分割文本
#     sentences=re.split(r'[.!?\?!]',text)
#     #过滤空句并取出首尾空格
#     sentences=[s.strip() for s in sentences if s.strip()]
#     return sentences

# 添加健康检查路由

@app.get("/")
async def root():
    return {"message": "后端服务正常运行", "status": "ok"}


@app.post("/api/chat")
async def chat(request:ChatRequest):
    #处理聊天请求，目前直接套用normal_chat_flow
    return await normal_chat_flow(request)

#聊天流程处理函数
async def normal_chat_flow(request:ChatRequest):
    """
    正常的聊天流程处理函数。首先通过chat_service.generate_reply处理传入的message，返回reply文字内容

    Args:
    request (ChatRequest): 包含聊天请求信息的对象，包括request.message和request.session_id。

    Returns:
    JSONResponse: 包含聊天回复信息的JSON响应对象。

    """
    #调用聊天服务生成回复
    reply= await chat_service.generate_reply(
        request.message, 
        request.session_id
    )

    print("-- /api/chat --")  # 打印接口调用信息
    print("reply:", reply)     # 打印回复内容

    return JSONResponse(
            content={
                "message": reply,           # 回复文本
            }
        )
    

@app.post("/api/upload")
async def upload_file(file:UploadFile=File(...)):
    #保存临时文件
    #获取上传文件的后缀名（.odf,.docx）
    suffix=os.path.splitext(file.filename)[-1].lower()
    #创建一个临时文件用于保存上传内容
    with tempfile.NamedTemporaryFile(delete=False,suffix=suffix) as tmp:
        #读取上传文件的全部内容
        content=await file.read()
        #写入临时文件
        tmp.write(content)
        #记录临时文件路径
        tmp_path=tmp.name
    
    # 读取文本内容
    text = ""
    if suffix == ".pdf":
        # 如果是 PDF 文件，使用 PyPDF2 读取每一页的文本
        with open(tmp_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                # 提取每页文本并拼接
                text += page.extract_text() or ""
    elif suffix in [".doc", ".docx"]:
        # 如果是 Word 文档，使用 python-docx 读取所有段落
        doc = Document(tmp_path)
        for para in doc.paragraphs:
            # 拼接每个段落的文本
            text += para.text + "\n"
    else:
        # 其他类型文件，按 utf-8 解码为字符串
        text = content.decode("utf-8", errors="ignore")
    
    # 删除临时文件，释放空间
    os.remove(tmp_path)

    # 用LLM总结，加入性格设定
    # 设定虚拟助手的性格
    character_setting="你是一个温柔、乐观、喜欢用比喻和鼓励的话语和用户交流的虚拟助手。"
        # 构造用于总结的 prompt，要求自然口语、完整段落等
    prompt = (
        f"{character_setting}\n"
        "请用自然口语、完整段落、不要列表、不要星号、不要编号，像和朋友聊天一样总结以下文档内容。"
        "表达要富有情感和语气，适当使用强调和重音词汇，让听起来更像真人说话：\n"
        f"{text[:4000]}"  # 只取前4000字符，防止内容过长
    )
    # 调用 LLM 服务生成总结回复
    reply = await chat_service.llm_service.generate_response(prompt)

    # 手动将文档总结对话添加到历史记录中
    chat_service.conversation_history.add_dialog(
        f"请总结上传的{suffix}文档内容", 
        reply
    )

    return {
            "summary": reply,           # 总结文本
        }  