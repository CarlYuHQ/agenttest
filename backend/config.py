import os

class Config:
    # ''' LLM配置 ,deepseek示例 , openai格式''' 
    # LLM_API_URL = "https://api.deepseek.com/v1/chat/completions"
    # LLM_API_KEY = ""    # 填写你的 LLM API 密钥，这里用deepseek，别的还没测试过
    # LLM_MODEL = "deepseek-chat"

    ''' LLM配置 ,deepseek示例 , openai格式'''
    LLM_API_URL = "https://openrouter.ai/api/v1/chat/completions"
    LLM_API_KEY = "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"   # 填写你的 deepseek API 密钥
    # LLM_MODEL = "deepseek/deepseek-r1:free"
    LLM_MODEL = "deepseek/deepseek-r1-distill-llama-70b:free"

    
    # ''' LLM配置 ,阿里云示例，测试成功，dashscope格式已支持 ''' 
    # LLM_API_URL = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
    # LLM_API_KEY = os.getenv("DASHSCOPE_API_KEY")
    # LLM_MODEL = "qwen-plus"  # 新增LLM模型配置

    # ''' 向量模型配置 '''
    # EMBEDDING_API_KEY = os.getenv("DASHSCOPE_API_KEY")
    # EMBEDDING_API_URL = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-embeddings/embeddings"
    # EMBEDDING_MODEL = "text-embedding-v3"
    # EMBEDDING_DIMENSION = 1024
    

    ''' 对话历史配置 '''
    MAX_TURNS = 20

