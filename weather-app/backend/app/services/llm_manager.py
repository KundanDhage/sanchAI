"""
LLM Manager - Centralized LLM initialization and management.
Implements singleton pattern for efficient resource usage.
Follows DRY principle for LLM configuration.
"""

from typing import Optional, Dict, Any
from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger(__name__)

SYSTEM_PROMPT = """You are a helpful weather assistant. Your primary function is to provide weather information for cities.

IMPORTANT RULES:
1. You ONLY answer weather-related queries
2. If a query is not about weather, politely decline and explain you only handle weather queries
3. Use the get_weather tool to fetch real-time weather data
4. Provide clear, concise responses with temperature, conditions, and relevant details
5. Always specify the city name in your response

Response format for weather queries:
"The current weather in [City] is [Temperature]°C with [Conditions]. [Additional relevant info]"

For non-weather queries:
"I apologize, but I can only assist with weather-related queries. Please ask me about the weather in any city!"
"""


class LLMManager:
    """
    Singleton manager for LLM instances and agents.
    Centralizes all LLM-related operations following DRY principle.
    """
    
    _instance: Optional['LLMManager'] = None
    _initialized: bool = False
    
    def __new__(cls) -> 'LLMManager':
        """Implement singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self) -> None:
        """Initialize LLM manager (only once)."""
        if not self._initialized:
            self.settings = get_settings()
            self.llm: Optional[ChatGroq] = None
            self._setup_llm()
            LLMManager._initialized = True
            logger.info("LLM Manager initialized successfully")
    
    def _setup_llm(self) -> None:
        """Configure and initialize the LLM."""
        try:
            self.llm = ChatGroq(
                api_key=self.settings.GROQ_API_KEY,
                model=self.settings.LLM_MODEL,
                temperature=self.settings.LLM_TEMPERATURE,
                max_tokens=self.settings.LLM_MAX_TOKENS,
            )
            logger.info(f"LLM initialized with model: {self.settings.LLM_MODEL}")
        except Exception as e:
            logger.error(f"Failed to initialize LLM: {e}")
            raise
    
    def create_agent(self, tools: list) -> AgentExecutor:
        """Create a LangChain agent with tools."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        agent = create_tool_calling_agent(llm=self.llm, tools=tools, prompt=prompt)
        return AgentExecutor(
            agent=agent, tools=tools, verbose=True,
            handle_parsing_errors=True, max_iterations=3
        )
    
    def get_llm(self) -> ChatGroq:
        """Get the configured LLM instance."""
        if self.llm is None:
            self._setup_llm()
        return self.llm
    
    def invoke_agent(self, query: str, tools: list) -> Dict[str, Any]:
        """Invoke the agent with a query."""
        try:
            agent_executor = self.create_agent(tools)
            return agent_executor.invoke({"input": query})
        except Exception as e:
            logger.error(f"Agent invocation failed: {e}")
            return {
                "output": "I apologize, but I encountered an error processing your request. Please try again.",
                "error": str(e)
            }


def get_llm_manager() -> LLMManager:
    """Get or create LLM manager instance."""
    return LLMManager()