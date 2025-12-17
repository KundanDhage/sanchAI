/**
 * ChatMessage component for displaying individual messages
 */

import React from 'react';
import { Message } from '../types';
import '../styles/ChatMessage.css';

interface ChatMessageProps {
  message: Message;
}

export const ChatMessage: React.FC<ChatMessageProps> = ({ message }) => {
  const isUser = message.sender === 'user';
  
  return (
    <div className={`message ${isUser ? 'message-user' : 'message-assistant'}`}>
      <div className="message-content">
        <div className="message-header">
          <span className="message-sender">
            {isUser ? '👤 You' : '🤖 Weather Assistant'}
          </span>
          <span className="message-time">
            {message.timestamp.toLocaleTimeString([], { 
              hour: '2-digit', 
              minute: '2-digit' 
            })}
          </span>
        </div>
        <div className="message-text">{message.text}</div>
      </div>
    </div>
  );
};