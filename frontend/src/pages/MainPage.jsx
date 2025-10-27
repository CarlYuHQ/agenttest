// frontend/src/pages/MainPage.jsx
import { useState, useRef } from 'react';
import MessageList from '../components/Chat/MessageList';
import InputArea from '../components/Chat/InputArea';
import Sidebar from '../components/Sidebar';
import '../App.css';
import LoadingDots from '../components/LoadingDots';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

export default function MainPage() {
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const fileInputRef = useRef();

  // 解析可能包含在代码块中的JSON
  const parseJsonResponse = (content) => {
    try {
      // 首先尝试直接解析
      return JSON.parse(content);
    } catch (e) {
      // 如果直接解析失败，尝试提取代码块中的JSON
      const jsonMatch = content.match(/```json\s*({.*?})\s*```/s);
      if (jsonMatch) {
        try {
          return JSON.parse(jsonMatch[1]);
        } catch (e2) {
          console.error('Failed to parse JSON from code block:', e2);
        }
      }
      // 如果还失败，尝试直接查找大括号内的内容
      const braceMatch = content.match(/{.*}/s);
      if (braceMatch) {
        try {
          return JSON.parse(braceMatch[0]);
        } catch (e3) {
          console.error('Failed to parse JSON from braces:', e3);
        }
      }
      // 如果都失败了，返回null表示解析失败
      return null;
    }
  };

  /**处理用户发送消息的函数
   * 
   * @param {string} message - 用户发送的消息内容
   * 
   * @description
   * 该函数负责处理用户发送的消息，包括：
   * 1. 向后端API发送消息请求
   * 2. 接收并处理AI回复
   * 3. 更新消息列表状态
   * 
   * @example
   * handleSendMessage("你好，今天天气怎么样？");
   * 
   * @returns {Promise<void>} 无返回值的异步函数
   */
  const handleSendMessage = async (message) => {
    if (!message.trim()) return;
    setLoading(true);
    try {
      const response = await fetch(`${API_BASE_URL}/api/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          message: message,
          session_id: 'default' 
        }),
      });
      
      const data = await response.json();
      
      // 解析可能包含在代码块中的JSON响应
      let parsedData = data;
      if (data.message) {
        const parsedMessage = parseJsonResponse(data.message);
        if (parsedMessage && typeof parsedMessage === 'object') {
          parsedData = {
            ...data,
            message: parsedMessage.reply || data.message,
          };
          
          // 如果有user_info字段，也可以处理
          if (parsedMessage.user_info) {
            // 这里可以处理用户信息更新逻辑
            console.log('User info updated:', parsedMessage.user_info);
          }
        }
      }
      
      // 更新消息列表
      setMessages([
        ...messages,
        { type: 'user', content: message },
        { type: 'assistant', content: parsedData.message }
      ]);
      
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  // 文件上传处理
  const handleUpload = async (file) => {
    if (!file) return;
    const formData = new FormData();
    formData.append('file', file);
    setLoading(true);
    try {
      const response = await fetch(`${API_BASE_URL}/api/upload`, {
        method: 'POST',
        body: formData,
      });
      const data = await response.json();
      
      // 解析可能包含在代码块中的JSON响应
      let parsedData = data;
      if (data.summary) {
        const parsedSummary = parseJsonResponse(data.summary);
        if (parsedSummary && typeof parsedSummary === 'object' && parsedSummary.reply) {
          parsedData = {
            ...data,
            summary: parsedSummary.reply
          };
        }
      }
      
      // 更新消息列表
      setMessages([
        ...messages,
        { type: 'user', content: '上传文档并请求总结' },
        { type: 'assistant', content: parsedData.summary }
      ]);
      
    } catch (error) {
      console.error('上传失败:', error);
    } finally {
      setLoading(false);
    }
  };

  // 获取最后一条助手消息
  const lastAssistantMessage = messages
    .filter(msg => msg.type === 'assistant')
    .at(-1);

  return (
    <div className="app">
      {/* 简化的消息显示区域 */}
      <div className="message-display-area">
        {loading ? (
          <div className="loading-text">
            <LoadingDots />
          </div>
        ) : lastAssistantMessage && (
          <div className="assistant-message">
            {lastAssistantMessage.content}
          </div>
        )}
      </div>

      {/* 侧边栏按钮 */}
      <button 
        className="sidebar-toggle-btn"
        onClick={() => setSidebarOpen(true)}
      >
        ☰ 聊天记录
      </button>

      <MessageList messages={messages} />
      <InputArea 
        input={input}
        setInput={setInput}
        onSendMessage={handleSendMessage}
        fileInputRef={fileInputRef}
        onFileUpload={handleUpload}
        disabled={loading}
      />

      <Sidebar 
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
        messages={messages}
      />
    </div>
  );
}