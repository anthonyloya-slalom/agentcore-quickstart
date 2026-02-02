import React, { useState, useEffect, useRef } from 'react';
import {
  IconPackage,
  IconSearch,
  IconStar,
  IconTrendingUp,
  IconArrowUp
} from '@tabler/icons-react';
import MessageList from './MessageList';
import { sendMessage } from '../services/api';
import './ChatInterface.css';

const SUGGESTION_CARDS = [
  {
    icon: IconPackage,
    title: 'Check Inventory',
    description: 'Find product availability by SKU, size, or color',
    query: 'Do we have Go Walk 6 in size 9?'
  },
  {
    icon: IconSearch,
    title: 'Search Products',
    description: 'Browse our catalog by category or features',
    query: 'Show me our running shoes'
  },
  {
    icon: IconStar,
    title: 'Customer Reviews',
    description: 'See ratings, reviews, and fit feedback',
    query: 'What do customers say about work shoes?'
  },
  {
    icon: IconTrendingUp,
    title: 'Upsell & Cross-sell',
    description: 'Get smart product recommendations',
    query: 'Customer is looking at SKU-216011, any upsell opportunities?'
  }
];

const QUICK_PROMPTS = [
  "What's in the backroom?",
  "Show me best sellers",
  "Find shoes with arch support"
];

function ChatInterface({ storeId, chatStarted, onChatStart }) {
  const [messages, setMessages] = useState([]);
  const [sessionId, setSessionId] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [inputValue, setInputValue] = useState('');
  const messagesEndRef = useRef(null);
  const textareaRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  useEffect(() => {
    if (!chatStarted) {
      setMessages([]);
      setSessionId(null);
      setInputValue('');
    }
  }, [chatStarted]);

  const handleSendMessage = async (message) => {
    console.log('🔵 [ChatInterface] handleSendMessage called with:', message);

    if (!message.trim() || isLoading) {
      console.log('⚠️ [ChatInterface] Message empty or already loading, ignoring');
      return;
    }

    console.log('🔵 [ChatInterface] Starting chat, storeId:', storeId, 'sessionId:', sessionId);
    onChatStart();

    const userMessage = {
      role: 'user',
      content: message,
      timestamp: new Date().toISOString()
    };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      console.log('🔵 [ChatInterface] Calling sendMessage API...');
      const response = await sendMessage(message, storeId, sessionId);
      console.log('✅ [ChatInterface] Got response:', response);

      if (response.session_id) {
        console.log('🔵 [ChatInterface] Setting session ID:', response.session_id);
        setSessionId(response.session_id);
      }

      const assistantMessage = {
        role: 'assistant',
        content: response.response,
        timestamp: response.timestamp
      };
      console.log('🔵 [ChatInterface] Adding assistant message to state');
      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('❌ [ChatInterface] Error caught:', error);
      const errorMessage = {
        role: 'assistant',
        content: `Sorry, I encountered an error: ${error.message}. Please try again.`,
        timestamp: new Date().toISOString(),
        isError: true
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
      console.log('🔵 [ChatInterface] Request completed, loading=false');
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (inputValue.trim()) {
      handleSendMessage(inputValue);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const adjustTextareaHeight = () => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = Math.min(textareaRef.current.scrollHeight, 150) + 'px';
    }
  };

  useEffect(() => {
    adjustTextareaHeight();
  }, [inputValue]);

  if (!chatStarted) {
    return (
      <div className="chat-welcome">
        <div className="welcome-content">
          <h1 className="welcome-title">Hi, Store Associate!</h1>
          <p className="welcome-subtitle">How can I assist you today?</p>

          <div className="suggestion-cards">
            {SUGGESTION_CARDS.map((card, idx) => (
              <button
                key={idx}
                className="suggestion-card"
                onClick={() => handleSendMessage(card.query)}
              >
                <div className="card-icon">
                  <card.icon size={32} stroke={1.5} />
                </div>
                <h3 className="card-title">{card.title}</h3>
                <p className="card-description">{card.description}</p>
              </button>
            ))}
          </div>

          <div className="input-area">
            <form onSubmit={handleSubmit} className="input-form">
              <div className="input-wrapper">
                <textarea
                  ref={textareaRef}
                  className="message-input"
                  placeholder="Ask me anything..."
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  onKeyDown={handleKeyDown}
                  rows="1"
                />
                <button
                  type="submit"
                  className="submit-btn"
                  disabled={!inputValue.trim()}
                >
                  <IconArrowUp size={20} />
                </button>
              </div>
            </form>

            <div className="quick-prompts">
              {QUICK_PROMPTS.map((prompt, idx) => (
                <button
                  key={idx}
                  className="quick-prompt"
                  onClick={() => handleSendMessage(prompt)}
                >
                  {prompt}
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="chat-active">
      <MessageList
        messages={messages}
        isLoading={isLoading}
        messagesEndRef={messagesEndRef}
      />

      <div className="input-area">
        <form onSubmit={handleSubmit} className="input-form">
          <div className="input-wrapper">
            <textarea
              ref={textareaRef}
              className="message-input"
              placeholder="Ask me anything..."
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyDown={handleKeyDown}
              rows="1"
            />
            <button
              type="submit"
              className="submit-btn"
              disabled={!inputValue.trim() || isLoading}
            >
              <IconArrowUp size={20} />
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default ChatInterface;
