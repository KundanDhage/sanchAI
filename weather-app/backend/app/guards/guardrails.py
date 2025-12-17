"""
Guardrails for input validation and content filtering.
Ensures queries are weather-related and safe.
"""

import re
from typing import Tuple
from app.core.logger import get_logger

logger = get_logger(__name__)


class WeatherGuardrail:
    """Validates and filters weather-related queries."""
    
    # Weather-related keywords and patterns
    WEATHER_KEYWORDS = {
        "weather", "temperature", "temp", "climate", "forecast",
        "rain", "sunny", "cloudy", "wind", "humidity", "hot", "cold",
        "degrees", "celsius", "fahrenheit", "precipitation", "storm",
        "snow", "fog", "mist", "clear", "overcast", "conditions"
    }
    
    # City/location patterns
    LOCATION_PATTERNS = [
        r'\b(?:in|of|at|for)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\b',
        r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\s+(?:weather|temperature|forecast)\b',
    ]
    
    @classmethod
    def is_weather_related(cls, query: str) -> bool:
        """
        Check if query is weather-related.
        
        Args:
            query: User's input query
            
        Returns:
            True if query is weather-related
        """
        query_lower = query.lower()
        
        # Check for weather keywords
        has_weather_keyword = any(
            keyword in query_lower for keyword in cls.WEATHER_KEYWORDS
        )
        
        logger.info(f"Query: '{query}' - Weather-related: {has_weather_keyword}")
        return has_weather_keyword
    
    @classmethod
    def extract_location(cls, query: str) -> str:
        """
        Extract location from query.
        
        Args:
            query: User's input query
            
        Returns:
            Extracted location or empty string
        """
        for pattern in cls.LOCATION_PATTERNS:
            match = re.search(pattern, query)
            if match:
                return match.group(1)
        
        # Fallback: extract capitalized words
        words = query.split()
        for word in words:
            if word and word[0].isupper() and len(word) > 2:
                return word
        
        return ""
    
    @classmethod
    def validate_and_extract(cls, query: str) -> Tuple[bool, str, str]:
        """
        Validate query and extract information.
        
        Args:
            query: User's input query
            
        Returns:
            Tuple of (is_valid, location, reason)
        """
        # Basic sanitization
        query = query.strip()
        
        if not query:
            return False, "", "Empty query"
        
        if len(query) > 500:
            return False, "", "Query too long"
        
        # Check if weather-related
        if not cls.is_weather_related(query):
            return False, "", "Not a weather-related query"
        
        # Extract location
        location = cls.extract_location(query)
        
        return True, location, "Valid weather query"


class SafetyGuardrail:
    """Ensures content safety and prevents malicious inputs."""
    
    BLOCKED_PATTERNS = [
        r'<script', r'javascript:', r'onerror=', r'onclick=',
        r'eval\(', r'exec\(', r'__import__', r'system\('
    ]
    
    @classmethod
    def is_safe(cls, text: str) -> bool:
        """
        Check if text is safe from injection attacks.
        
        Args:
            text: Input text to validate
            
        Returns:
            True if text is safe
        """
        text_lower = text.lower()
        
        for pattern in cls.BLOCKED_PATTERNS:
            if re.search(pattern, text_lower):
                logger.warning(f"Blocked unsafe pattern: {pattern}")
                return False
        
        return True