"""
Weather service with tool implementation.
Provides weather data retrieval functionality.
"""

import random
from typing import Dict, Any
from langchain.tools import Tool
from app.core.logger import get_logger

logger = get_logger(__name__)


class WeatherService:
    """Service for fetching weather information."""
    
    # Mock weather data for demonstration
    # In production, integrate with OpenWeatherMap or similar API
    MOCK_WEATHER_DATA = {
        "pune": {"temp": 24, "condition": "clear", "humidity": 65, "wind": 12},
        "mumbai": {"temp": 28, "condition": "partly cloudy", "humidity": 78, "wind": 15},
        "delhi": {"temp": 18, "condition": "foggy", "humidity": 82, "wind": 8},
        "bangalore": {"temp": 22, "condition": "pleasant", "humidity": 60, "wind": 10},
        "kolkata": {"temp": 26, "condition": "humid", "humidity": 85, "wind": 14},
    }
    
    @classmethod
    def get_weather(cls, city: str) -> str:
        """
        Fetch weather data for a city.
        
        Args:
            city: City name
            
        Returns:
            Weather information string
        """
        try:
            city_lower = city.lower().strip()
            logger.info(f"Fetching weather for: {city}")
            
            # Check mock data
            if city_lower in cls.MOCK_WEATHER_DATA:
                data = cls.MOCK_WEATHER_DATA[city_lower]
                return cls._format_weather_response(city, data)
            
            # Generate random data for other cities
            data = cls._generate_mock_weather()
            return cls._format_weather_response(city, data)
            
        except Exception as e:
            logger.error(f"Error fetching weather: {e}")
            return f"Unable to fetch weather data for {city}. Please try again."
    
    @classmethod
    def _generate_mock_weather(cls) -> Dict[str, Any]:
        """Generate mock weather data."""
        return {
            "temp": random.randint(15, 35),
            "condition": random.choice([
                "clear", "cloudy", "partly cloudy", "rainy", "sunny"
            ]),
            "humidity": random.randint(40, 90),
            "wind": random.randint(5, 25)
        }
    
    @classmethod
    def _format_weather_response(cls, city: str, data: Dict[str, Any]) -> str:
        """
        Format weather data into human-readable response.
        
        Args:
            city: City name
            data: Weather data dictionary
            
        Returns:
            Formatted weather string
        """
        return (
            f"The current weather in {city.title()} is {data['temp']}°C "
            f"with {data['condition']} conditions. "
            f"Humidity is {data['humidity']}% and wind speed is {data['wind']} km/h."
        )
    
    @classmethod
    def create_weather_tool(cls) -> Tool:
        """
        Create LangChain tool for weather queries.
        
        Returns:
            Configured Tool instance
        """
        return Tool(
            name="get_weather",
            description=(
                "Fetches current weather information for a specified city. "
                "Input should be a city name (e.g., 'Pune', 'Mumbai', 'Delhi'). "
                "Returns temperature, weather conditions, humidity, and wind speed."
            ),
            func=cls.get_weather
        )