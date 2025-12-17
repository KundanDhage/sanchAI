"""
Data models for API requests and responses.
Uses Pydantic for validation and serialization.
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    
    message: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="User's query message"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "What's the weather in Pune?"
            }
        }


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    
    response: str = Field(..., description="Assistant's response")
    is_weather_query: bool = Field(..., description="Whether query was weather-related")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        json_schema_extra = {
            "example": {
                "response": "The current temperature in Pune is 24°C with clear skies.",
                "is_weather_query": True,
                "timestamp": "2024-12-17T10:30:00"
            }
        }


class HealthResponse(BaseModel):
    """Health check response model."""
    
    status: str = Field(default="healthy")
    version: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)