/**
 * ChatInput component for user message input
 */

import React, { useState, FormEvent } from 'react';
import '../styles/ChatInput.css';

interface ChatInputProps {
  onSend: (message: string) => void;
  disabled: boolean;
}

export const ChatInput: React.FC<ChatInputProps> = ({ onSend, disabled }) => {
  const [input, setInput] = useState('');

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    
    if (input.trim() && !disabled) {
      onSend(input.trim());
      setInput('');
    }
  };

  return (
    <form className="chat-input-container" onSubmit={handleSubmit}>
      <input
        type="text"
        className="chat-input"
        placeholder="Ask about weather in any city..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
        disabled={disabled}
        maxLength={500}
      />
      <button 
        type="submit" 
        className="send-button"
        disabled={disabled || !input.trim()}
      >
        {disabled ? '...' : 'Send'}
      </button>
    </form>
  );
};