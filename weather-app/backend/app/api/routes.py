"""
API routes for the application.
Defines endpoints for chat and health checks.
"""

from fastapi import APIRouter, HTTPException, status
from app.models import ChatRequest, ChatResponse, HealthResponse
from app.services import get_chat_service
from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger(__name__)
router = APIRouter()
settings = get_settings()


@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
    summary="Process chat query",
    description="Send a message and receive a weather-related response"
)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Process user's chat message.
    
    Args:
        request: ChatRequest with user message
        
    Returns:
        ChatResponse with assistant's reply
        
    Raises:
        HTTPException: If processing fails
    """
    try:
        logger.info(f"Received chat request: {request.message}")
        
        # Get chat service and process query
        chat_service = get_chat_service()
        result = chat_service.process_query(request.message)
        
        if not result.get("success", False):
            logger.warning(f"Query processing unsuccessful: {result}")
        
        return ChatResponse(
            response=result["response"],
            is_weather_query=result.get("is_weather_query", False)
        )
        
    except Exception as e:
        logger.error(f"Chat endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process your request. Please try again."
        )


@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Health check",
    description="Check if the API is running"
)
async def health() -> HealthResponse:
    """
    Health check endpoint.
    
    Returns:
        HealthResponse with status information
    """
    return HealthResponse(
        status="healthy",
        version=settings.APP_VERSION
    )