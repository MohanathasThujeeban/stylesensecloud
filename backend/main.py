"""
StyleSense Cloud - FastAPI Backend
Main entry point for the AI agent orchestration system
"""
import os
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from datetime import datetime

from orchestration.input_handler import InputHandler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="StyleSense AI Agent API",
    description="AI-powered fashion assistant with agent orchestration",
    version="1.0.0"
)

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this based on your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize input handler
input_handler = InputHandler()


# Request/Response Models
class UserRequest(BaseModel):
    """Model for incoming user requests from frontend"""
    message: Optional[str] = Field(None, description="User's message or query")
    query: Optional[str] = Field(None, description="Alternative field for user query")
    user_input: Optional[str] = Field(None, description="Alternative field for user input")
    user_id: Optional[str] = Field(None, description="User identifier")
    session_id: Optional[str] = Field(None, description="Session identifier")
    context: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional context")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "I'm looking for a summer dress for a beach party",
                "user_id": "user123",
                "session_id": "session456",
                "context": {
                    "previous_preferences": "casual style",
                    "budget": "moderate"
                }
            }
        }


class AgentResponse(BaseModel):
    """Model for responses sent to frontend"""
    status: str
    message: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    timestamp: str
    

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "service": "StyleSense AI Agent API",
        "status": "running",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/chat", response_model=AgentResponse)
async def chat_endpoint(request: UserRequest):
    """
    Main chat endpoint - receives messages from frontend and processes through input handler.
    
    This endpoint:
    1. Receives user input from the frontend
    2. Validates the input structure
    3. Sends to input handler for processing
    4. Returns structured response
    
    Args:
        request: UserRequest object containing user message and context
        
    Returns:
        AgentResponse with processing results
    """
    try:
        logger.info(f"Received chat request: {request.message or request.query or request.user_input}")
        
        # Convert request to dictionary for processing
        user_input = request.model_dump()
        
        # Step 1: Validate input
        if not input_handler.validate(user_input):
            raise HTTPException(
                status_code=400, 
                detail="Invalid input structure. Please provide a message, query, or user_input field."
            )
        
        # Step 2: Extract and structure the plan
        plan = input_handler.extract_plan(user_input)
        logger.info(f"Extracted plan with intent: {plan.get('intent')}")
        
        # Step 3: Process through input handler (prepare for agent orchestration)
        # TODO: In next phase, this will be sent to task planner and agent dispatcher
        # For now, we return the structured plan
        
        response_data = {
            "plan": plan,
            "intent": plan.get("intent"),
            "message": f"Request received and processed. Intent detected: {plan.get('intent')}",
            "next_steps": "Plan is ready for agent orchestration"
        }
        
        # Step 4: Format and return response
        formatted_response = input_handler.format_response(response_data)
        
        return AgentResponse(
            status=formatted_response["status"],
            message="Request processed successfully",
            data=formatted_response["data"],
            timestamp=formatted_response["timestamp"]
        )
        
    except HTTPException:
        raise
    except ValueError as ve:
        logger.error(f"Validation error: {str(ve)}")
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error(f"Unexpected error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500, 
            detail=f"Internal server error: {str(e)}"
        )


@app.post("/process", response_model=AgentResponse)
async def process_endpoint(request: UserRequest):
    """
    Alternative processing endpoint with the same functionality as /chat.
    Useful for different frontend integration patterns.
    """
    return await chat_endpoint(request)


# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Handle 404 errors"""
    return {
        "status": "error",
        "message": "Endpoint not found",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(exc)}")
    return {
        "status": "error",
        "message": "Internal server error",
        "timestamp": datetime.utcnow().isoformat()
    }


if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment or use default
    port = int(os.getenv("PORT", 8000))
    
    logger.info(f"Starting StyleSense AI Agent API on port {port}")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True,  # Enable auto-reload during development
        log_level="info"
    )
