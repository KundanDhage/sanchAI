/**
 * TypeScript type definitions for the application
 */

export interface Message {
  id: string;
  text: string;
  sender: 'user' | 'assistant';
  timestamp: Date;
  isWeatherQuery?: boolean;
}

export interface ChatRequest {
  message: string;
}

export interface ChatResponse {
  response: string;
  is_weather_query: boolean;
  timestamp: string;
}

export interface ApiError {
  detail: string;
}