"""
Chat service orchestrating LLM and weather operations.
Handles query processing and response generation.
"""

from typing import Dict, Any
from app.services.llm_manager import get_llm_manager
from app.services.weather_service import WeatherService
from app.guards import WeatherGuardrail, SafetyGuardrail
from app.core.logger import get_logger

logger = get_logger(__name__)


class ChatService:
    """Service for processing chat queries."""
    
    def __init__(self):
        """Initialize chat service with LLM manager and tools."""
        self.llm_manager = get_llm_manager()
        self.weather_tool = WeatherService.create_weather_tool()
        self.tools = [self.weather_tool]
        logger.info("Chat service initialized")
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """
        Process user query and generate response.
        
        Args:
            query: User's input message
            
        Returns:
            Dictionary with response and metadata
        """
        try:
            # Apply safety guardrails
            if not SafetyGuardrail.is_safe(query):
                return self._create_error_response(
                    "Your query contains unsafe content. Please rephrase."
                )
            
            # Validate weather-related query
            is_valid, location, reason = WeatherGuardrail.validate_and_extract(query)
            
            if not is_valid:
                return self._create_out_of_context_response()
            
            # Invoke LLM agent with weather tool
            logger.info(f"Processing weather query: {query}")
            result = self.llm_manager.invoke_agent(query, self.tools)
            
            return {
                "response": result.get("output", "No response generated"),
                "is_weather_query": True,
                "location": location,
                "success": True
            }
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return self._create_error_response(
                "An error occurred while processing your request."
            )
    
    def _create_out_of_context_response(self) -> Dict[str, Any]:
        """
        Create response for non-weather queries.
        
        Returns:
            Out of context response dictionary
        """
        return {
            "response": (
                "I apologize, but I can only assist with weather-related queries. "
                "Please ask me about the weather in any city! "
                "For example: 'What's the weather in Pune?' or 'Tell me the temperature in Mumbai.'"
            ),
            "is_weather_query": False,
            "success": True
        }
    
    def _create_error_response(self, message: str) -> Dict[str, Any]:
        """
        Create error response.
        
        Args:
            message: Error message
            
        Returns:
            Error response dictionary
        """
        return {
            "response": message,
            "is_weather_query": False,
            "success": False
        }


def get_chat_service() -> ChatService:
    """
    Get or create chat service instance.
    
    Returns:
        ChatService instance
    """
    return ChatService()