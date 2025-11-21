"""
Input Handler for StyleSense AI Agent System
Validates and processes incoming requests from the frontend
"""
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class InputHandler:
    """
    Handles validation and extraction of user input from frontend requests.
    Prepares data for the AI agent orchestration system.
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def validate(self, user_input: Dict[str, Any]) -> bool:
        """
        Validate the incoming user input structure.
        
        Args:
            user_input: Dictionary containing user request data
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            # Check if required fields exist
            if not isinstance(user_input, dict):
                self.logger.error("Input is not a dictionary")
                return False
            
            # Check for at least one of the required fields
            required_fields = ["message", "query", "user_input"]
            has_required_field = any(field in user_input for field in required_fields)
            
            if not has_required_field:
                self.logger.error(f"Missing required field. Must have one of: {required_fields}")
                return False
            
            self.logger.info("Input validation successful")
            return True
            
        except Exception as e:
            self.logger.error(f"Validation error: {str(e)}")
            return False
    
    def extract_plan(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract and structure the execution plan from user input.
        
        Args:
            user_input: Validated user input dictionary
            
        Returns:
            Dict containing structured plan for agent execution
        """
        try:
            # Extract the main message/query
            message = (
                user_input.get("message") or 
                user_input.get("query") or 
                user_input.get("user_input", "")
            )
            
            # Structure the plan
            plan = {
                "user_message": message,
                "intent": self._detect_intent(message),
                "context": user_input.get("context", {}),
                "metadata": {
                    "user_id": user_input.get("user_id"),
                    "session_id": user_input.get("session_id"),
                    "timestamp": user_input.get("timestamp")
                }
            }
            
            self.logger.info(f"Extracted plan with intent: {plan['intent']}")
            return plan
            
        except Exception as e:
            self.logger.error(f"Plan extraction error: {str(e)}")
            raise ValueError(f"Failed to extract plan: {str(e)}")
    
    def _detect_intent(self, message: str) -> str:
        """
        Detect the user's intent from their message.
        
        Args:
            message: User's message string
            
        Returns:
            str: Detected intent type
        """
        message_lower = message.lower()
        
        # Simple intent detection - can be enhanced with ML models
        if any(word in message_lower for word in ["recommend", "suggest", "show me", "find"]):
            return "product_search"
        elif any(word in message_lower for word in ["style", "outfit", "fashion", "look", "wear"]):
            return "style_advice"
        elif any(word in message_lower for word in ["help", "what can you do", "features"]):
            return "help"
        else:
            return "general_query"
    
    def format_response(self, results: Any) -> Dict[str, Any]:
        """
        Format the agent execution results for frontend consumption.
        
        Args:
            results: Results from agent execution
            
        Returns:
            Dict: Formatted response for frontend
        """
        try:
            return {
                "status": "success",
                "data": results,
                "timestamp": self._get_timestamp()
            }
        except Exception as e:
            self.logger.error(f"Response formatting error: {str(e)}")
            return {
                "status": "error",
                "message": str(e),
                "timestamp": self._get_timestamp()
            }
    
    def _get_timestamp(self) -> str:
        """Get current timestamp in ISO format"""
        from datetime import datetime
        return datetime.utcnow().isoformat()
