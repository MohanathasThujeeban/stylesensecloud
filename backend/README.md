# StyleSense Backend - FastAPI Server

## Overview
This is the backend API for the StyleSense AI Agent system. It handles incoming requests from the frontend and processes them through the input handler for AI agent orchestration.

## Architecture
```
Frontend (React Native) 
    ↓
FastAPI Backend (/chat endpoint)
    ↓
Input Handler (validation & extraction)
    ↓
[Future: Task Planner → Agent Dispatcher → AI Agents]
```

## Setup Instructions

### 1. Create Virtual Environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
# Copy the example env file
copy .env.example .env

# Edit .env and add your configuration
```

### 4. Run the Server
```bash
# Development mode (with auto-reload)
python main.py

# Or using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

### Health Check
```bash
GET /
GET /health
```

### Chat Endpoint
```bash
POST /chat
Content-Type: application/json

{
  "message": "I'm looking for a summer dress",
  "user_id": "user123",
  "session_id": "session456",
  "context": {}
}
```

### Process Endpoint
```bash
POST /process
# Same as /chat - alternative endpoint
```

## Testing the API

### Using cURL
```bash
# Health check
curl http://localhost:8000/

# Chat endpoint
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"Show me summer dresses\"}"
```

### Using Python requests
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={
        "message": "I need style advice for a beach party",
        "user_id": "user123"
    }
)
print(response.json())
```

## Project Structure
```
backend/
├── main.py                 # FastAPI app entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment configuration template
├── .env                   # Your local environment (not in git)
├── orchestration/         # Orchestration layer
│   ├── __init__.py
│   └── input_handler.py   # Input validation and processing
├── agents/                # AI agents (to be implemented)
└── venv/                  # Virtual environment
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Frontend Integration

### React Native Example
```typescript
const sendMessage = async (message: string) => {
  try {
    const response = await fetch('http://localhost:8000/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message,
        user_id: userId,
        session_id: sessionId,
        context: {}
      })
    });
    
    const data = await response.json();
    console.log('Response:', data);
    return data;
  } catch (error) {
    console.error('Error:', error);
  }
};
```

## Next Steps

1. ✅ FastAPI server setup
2. ✅ Input handler implementation
3. ✅ CORS configuration
4. ⏳ Task planner implementation
5. ⏳ Agent dispatcher setup
6. ⏳ AI agent integration (Style Advisor, Product Search)
7. ⏳ Database integration
8. ⏳ Firebase integration

## Development Notes

- The input handler currently detects intents: `product_search`, `style_advice`, `help`, `general_query`
- All requests are validated before processing
- Error handling is implemented for common scenarios
- Logging is configured for debugging

## Environment Variables

See `.env.example` for all available configuration options.

## Support

For questions or issues, refer to the architecture documentation in `ai_agent_architecture.md`.
