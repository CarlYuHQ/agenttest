from typing import Optional, Tuple
from llm import LLMService
from config import Config
from main_agent import MainAgent
from conversation import ConversationHistory

class ChatService:
    def __init__(self):
        # 初始化LLM服务，从配置中获取参数
        self.llm_service = LLMService(
            Config.LLM_API_KEY, 
            Config.LLM_API_URL,
            Config.LLM_MODEL  # 传递模型名称
        )
        
         
        # 初始化对话历史和主Agent
        self.conversation_history = ConversationHistory(max_turns=Config.MAX_TURNS)
        self.main_agent = MainAgent(self.llm_service, self.conversation_history)

    async def generate_reply(self, message: str, session_id: str) -> Tuple[str, Optional[bytes], str]:
        """
        生成回复
        :param message: 用户消息
        :param session_id: 会话ID
        :return: (回复文本)
        """
        try:
            # 使用 MainAgent 生成回复
            reply = await self.main_agent.reply(message)
            return reply
            
        except Exception as e:
            print(f"生成回复时出错了喵: {e}")
            return "对不起，我现在有点累了，能稍后再聊吗？"