import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import ProductCard from './ProductCard';
import ProductGrid from './ProductGrid';
import { IconChevronDown, IconChevronUp } from '@tabler/icons-react';
import './MessageList.css';

// Parse message content for product data and thinking blocks
function parseMessageContent(content) {
  // Ensure content is a string
  if (typeof content !== 'string') {
    return [{ type: 'text', content: String(content || '') }];
  }

  const parts = [];

  // Extract PRODUCT_CARD blocks
  const cardRegex = /```PRODUCT_CARD\n([\s\S]*?)\n```/g;
  const cardMatches = [];
  let match;

  while ((match = cardRegex.exec(content)) !== null) {
    cardMatches.push({
      start: match.index,
      end: cardRegex.lastIndex,
      data: match[1]
    });
  }

  // Extract PRODUCT_GRID blocks
  const gridRegex = /```PRODUCT_GRID\n([\s\S]*?)\n```/g;
  const gridMatches = [];

  while ((match = gridRegex.exec(content)) !== null) {
    gridMatches.push({
      start: match.index,
      end: gridRegex.lastIndex,
      data: match[1]
    });
  }

  // Extract THINKING blocks
  const thinkingRegex = /<thinking>([\s\S]*?)<\/thinking>/g;
  const thinkingMatches = [];

  while ((match = thinkingRegex.exec(content)) !== null) {
    thinkingMatches.push({
      start: match.index,
      end: thinkingRegex.lastIndex,
      data: match[1]
    });
  }

  // Combine all matches and sort by position
  const allMatches = [
    ...cardMatches.map(m => ({ ...m, type: 'product_card' })),
    ...gridMatches.map(m => ({ ...m, type: 'product_grid' })),
    ...thinkingMatches.map(m => ({ ...m, type: 'thinking' }))
  ].sort((a, b) => a.start - b.start);

  // Build parts array
  let lastIndex = 0;

  for (const match of allMatches) {
    // Add text before this match
    if (match.start > lastIndex) {
      const textBefore = content.substring(lastIndex, match.start).trim();
      if (textBefore) {
        parts.push({ type: 'text', content: textBefore });
      }
    }

    // Add the matched block
    try {
      if (match.type === 'product_card') {
        const productData = JSON.parse(match.data);
        parts.push({ type: 'product_card', data: productData });
      } else if (match.type === 'product_grid') {
        const productsData = JSON.parse(match.data);
        parts.push({ type: 'product_grid', data: productsData });
      } else if (match.type === 'thinking') {
        parts.push({ type: 'thinking', content: match.data.trim() });
      }
    } catch (e) {
      console.error(`Failed to parse ${match.type} data:`, e);
    }

    lastIndex = match.end;
  }

  // Add remaining text after all matches
  if (lastIndex < content.length) {
    const textAfter = content.substring(lastIndex).trim();
    if (textAfter) {
      parts.push({ type: 'text', content: textAfter });
    }
  }

  // If no special blocks found, return original content as text
  if (parts.length === 0) {
    parts.push({ type: 'text', content });
  }

  return parts;
}

function ThinkingBlock({ content }) {
  const [isExpanded, setIsExpanded] = useState(false);

  return (
    <div className="thinking-block">
      <button
        className="thinking-toggle"
        onClick={() => setIsExpanded(!isExpanded)}
      >
        {isExpanded ? <IconChevronUp size={16} /> : <IconChevronDown size={16} />}
        <span>Chain of Thought</span>
      </button>
      {isExpanded && (
        <div className="thinking-content">
          <ReactMarkdown>{content}</ReactMarkdown>
        </div>
      )}
    </div>
  );
}

function MessageList({ messages, isLoading, messagesEndRef }) {
  return (
    <div className="message-list">
      {messages.map((message, index) => {
        const contentParts = parseMessageContent(message.content);

        return (
          <div
            key={index}
            className={`message ${message.role} ${message.isError ? 'error' : ''}`}
          >
            <div className="message-avatar">
              {message.role === 'user' ? '👤' : '🤖'}
            </div>
            <div className="message-content">
              <div className="message-header">
                <span className="message-role">
                  {message.role === 'user' ? 'You' : 'Assistant'}
                </span>
                <span className="message-time">
                  {new Date(message.timestamp).toLocaleTimeString()}
                </span>
              </div>
              <div className="message-text">
                {contentParts.map((part, partIdx) => {
                  if (part.type === 'product_card') {
                    return <ProductCard key={partIdx} product={part.data} showFullDetails={true} />;
                  } else if (part.type === 'product_grid') {
                    return <ProductGrid key={partIdx} products={part.data} />;
                  } else if (part.type === 'thinking') {
                    return <ThinkingBlock key={partIdx} content={part.content} />;
                  } else {
                    return <ReactMarkdown key={partIdx}>{part.content}</ReactMarkdown>;
                  }
                })}
              </div>
            </div>
          </div>
        );
      })}

      {isLoading && (
        <div className="message assistant loading">
          <div className="message-avatar">🤖</div>
          <div className="message-content">
            <div className="message-text">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        </div>
      )}

      <div ref={messagesEndRef} />
    </div>
  );
}

export default MessageList;
