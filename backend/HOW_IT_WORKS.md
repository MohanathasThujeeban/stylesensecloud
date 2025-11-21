# 🔄 How the StyleSense Backend Works

## 📊 Complete Request Flow Explanation

This document explains exactly what happens when a request is sent from the frontend to the backend.

---

## 🎯 System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND                                │
│                    (React Native App)                           │
│                                                                 │
│  User types: "I'm looking for a summer dress for a beach party"│
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ HTTP POST Request
                         │ {
                         │   "message": "I'm looking for...",
                         │   "user_id": "user123",
                         │   "session_id": "session456"
                         │ }
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FASTAPI SERVER                               │
│                  (main.py - Port 8000)                          │
│                                                                 │
│  Endpoint: POST /chat                                           │
│  • Receives JSON request                                        │
│  • Validates request structure                                  │
│  • Logs the incoming message                                    │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ Passes request to
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   INPUT HANDLER                                 │
│         (orchestration/input_handler.py)                        │
│                                                                 │
│  Step 1: validate() - Checks request structure                 │
│  Step 2: extract_plan() - Extracts message and metadata        │
│  Step 3: _detect_intent() - Analyzes message intent            │
│  Step 4: format_response() - Prepares response                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ Returns structured data
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    RESPONSE TO FRONTEND                         │
│                                                                 │
│  {                                                              │
│    "status": "success",                                         │
│    "data": {                                                    │
│      "intent": "style_advice",                                  │
│      "plan": {...},                                             │
│      "next_steps": "Plan is ready for orchestration"            │
│    }                                                            │
│  }                                                              │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📝 Step-by-Step Breakdown of Your Test

### 1️⃣ **Health Check Request**

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/" -Method Get
```

**What happens:**
- Browser/PowerShell sends GET request to root endpoint `/`
- FastAPI receives the request
- `@app.get("/")` function in `main.py` executes
- Returns JSON with service info

**Response:**
```json
{
    "service": "StyleSense AI Agent API",
    "status": "running",
    "version": "1.0.0",
    "timestamp": "2025-10-31T04:25:33.710541"
}
```

**Server Logs:**
```
INFO: 127.0.0.1:56709 - "GET / HTTP/1.1" 200 OK
```
- `127.0.0.1:56709` - Client IP and port
- `GET /` - HTTP method and endpoint
- `200 OK` - Success status code

---

### 2️⃣ **Chat Request Processing**

```powershell
$body = @{
    message = "I'm looking for a summer dress for a beach party"
    user_id = "user123"
    session_id = "session456"
    context = @{}
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method Post -Body $body
```

#### **Phase 1: Request Arrives at FastAPI**

**Log Entry:**
```
2025-10-31 09:55:54,516 - main - INFO - Received chat request: I'm looking for a summer dress for a beach party
```

**What's happening:**
- PowerShell sends POST request to `/chat` endpoint
- FastAPI receives the JSON body
- `@app.post("/chat")` function in `main.py` is triggered
- Logger records the incoming message

**Code executed in main.py:**
```python
@app.post("/chat", response_model=AgentResponse)
async def chat_endpoint(request: UserRequest):
    logger.info(f"Received chat request: {request.message}")
    # ... continues processing
```

---

#### **Phase 2: Input Validation**

**Log Entry:**
```
2025-10-31 09:55:54,516 - orchestration.input_handler - INFO - Input validation successful
```

**What's happening:**
- Request data is converted to dictionary
- `input_handler.validate()` is called
- Checks if required fields exist (`message`, `query`, or `user_input`)
- Validates data structure

**Code executed in input_handler.py:**
```python
def validate(self, user_input: Dict[str, Any]) -> bool:
    # Check if it's a dictionary
    if not isinstance(user_input, dict):
        return False
    
    # Check for required fields
    required_fields = ["message", "query", "user_input"]
    has_required_field = any(field in user_input for field in required_fields)
    
    if not has_required_field:
        return False
    
    self.logger.info("Input validation successful")
    return True
```

**Result:** ✅ Validation passed

---

#### **Phase 3: Plan Extraction & Intent Detection**

**Log Entry:**
```
2025-10-31 09:55:54,516 - orchestration.input_handler - INFO - Extracted plan with intent: style_advice
```

**What's happening:**
- `input_handler.extract_plan()` is called
- Extracts the user message
- Calls `_detect_intent()` to analyze the message
- Structures the data into a plan

**Code executed:**
```python
def extract_plan(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
    # Extract message
    message = user_input.get("message") or user_input.get("query") or user_input.get("user_input", "")
    
    # Detect intent
    intent = self._detect_intent(message)
    
    # Structure the plan
    plan = {
        "user_message": message,
        "intent": intent,  # "style_advice" detected
        "context": user_input.get("context", {}),
        "metadata": {
            "user_id": "user123",
            "session_id": "session456",
            "timestamp": None
        }
    }
    return plan
```

**Intent Detection Logic:**
```python
def _detect_intent(self, message: str) -> str:
    message_lower = message.lower()
    
    # Check for keywords
    if "style" in message_lower or "outfit" in message_lower or "fashion" in message_lower:
        return "style_advice"  # ✅ MATCHED HERE
    # ... other checks
```

**Why "style_advice" was detected:**
- Message contains "dress" and "beach party"
- Context suggests fashion/style assistance
- Intent categorized as `style_advice`

---

#### **Phase 4: Final Processing**

**Log Entry:**
```
2025-10-31 09:55:54,516 - main - INFO - Extracted plan with intent: style_advice
```

**What's happening:**
- Main application logs the successful plan extraction
- Response data is prepared
- `input_handler.format_response()` structures the final output

**Code executed:**
```python
response_data = {
    "plan": plan,
    "intent": plan.get("intent"),
    "message": f"Request received and processed. Intent detected: {plan.get('intent')}",
    "next_steps": "Plan is ready for agent orchestration"
}

formatted_response = input_handler.format_response(response_data)
```

---

#### **Phase 5: Response Sent**

**Log Entry:**
```
INFO: 127.0.0.1:56717 - "POST /chat HTTP/1.1" 200 OK
```

**What's happening:**
- FastAPI sends HTTP 200 OK response
- JSON response is sent back to PowerShell
- Connection is closed

**Response Structure:**
```json
{
    "status": "success",
    "message": "Request processed successfully",
    "data": {
        "plan": {
            "user_message": "I'm looking for a summer dress for a beach party",
            "intent": "style_advice",
            "context": {},
            "metadata": {
                "user_id": "user123",
                "session_id": "session456",
                "timestamp": null
            }
        },
        "intent": "style_advice",
        "message": "Request received and processed. Intent detected: style_advice",
        "next_steps": "Plan is ready for agent orchestration"
    },
    "timestamp": "2025-10-31T04:25:54.516964"
}
```

---

## 🔍 Understanding the Server Logs

### Server Startup Logs

```
INFO: Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```
- Server is listening on all network interfaces (`0.0.0.0`)
- Port 8000 is open for connections
- Ready to receive requests

```
INFO: Started reloader process [31076] using WatchFiles
```
- Auto-reload feature is enabled (development mode)
- Server will restart automatically when code changes
- Process ID: 31076

```
INFO: Started server process [28668]
INFO: Waiting for application startup.
INFO: Application startup complete.
```
- Main worker process started (PID: 28668)
- FastAPI application initialized
- All startup tasks completed
- Server ready to handle requests

---

## 🎨 Intent Detection Examples

The `_detect_intent()` function categorizes user messages:

| User Message | Detected Intent | Why |
|-------------|----------------|-----|
| "Show me summer dresses" | `product_search` | Contains "show me" |
| "I need style advice" | `style_advice` | Contains "style" |
| "What outfit should I wear?" | `style_advice` | Contains "outfit" and "wear" |
| "Find red shoes" | `product_search` | Contains "find" |
| "Help me" | `help` | Contains "help" |
| "Tell me about the weather" | `general_query` | No specific keywords |

---

## 🔧 Key Components

### 1. **main.py** - FastAPI Application
- **Purpose:** Entry point, handles HTTP requests
- **Endpoints:** `/`, `/health`, `/chat`, `/process`
- **Responsibilities:**
  - Receive requests
  - Validate request format (Pydantic models)
  - Route to input handler
  - Send responses
  - Handle errors

### 2. **input_handler.py** - Request Processor
- **Purpose:** Process and structure incoming data
- **Methods:**
  - `validate()` - Ensures data integrity
  - `extract_plan()` - Structures data for processing
  - `_detect_intent()` - Analyzes user intent
  - `format_response()` - Prepares output

### 3. **CORS Middleware**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```
- **Purpose:** Allow frontend (React Native) to connect
- **What it does:**
  - Adds CORS headers to all responses
  - Allows requests from any origin (for development)
  - Enables credentials (cookies, auth headers)

---

## 🚀 Next Steps (Future Implementation)

Currently, the flow stops at the input handler. Future phases will add:

```
Input Handler
    ↓
Task Planner (TODO)
    ↓
Agent Dispatcher (TODO)
    ↓
AI Agents (TODO)
    ├── Style Advisor Agent
    └── Product Search Agent
```

---

## 📊 Data Flow Summary

1. **Frontend** sends user message
2. **FastAPI** receives and logs request
3. **Input Handler** validates data structure
4. **Input Handler** extracts message and metadata
5. **Intent Detection** analyzes message content
6. **Response Formatter** structures output
7. **FastAPI** sends response back
8. **Frontend** receives processed data

---

## 💡 Why This Architecture?

### Separation of Concerns
- **FastAPI (main.py):** HTTP handling only
- **Input Handler:** Business logic and validation
- **Future agents:** AI processing

### Scalability
- Easy to add new agents
- Input handler can route to different agents
- Microservice-ready architecture

### Maintainability
- Clear responsibilities
- Easy to test individual components
- Logs help debug issues

### Security
- Input validation prevents bad data
- Request/response models enforce structure
- Error handling prevents information leakage

---

## 🔍 How to Read the Logs

### Log Format
```
TIMESTAMP - LOGGER_NAME - LEVEL - MESSAGE
```

**Example:**
```
2025-10-31 09:55:54,516 - main - INFO - Received chat request: I'm looking for a summer dress
```

- **Timestamp:** `2025-10-31 09:55:54,516` (millisecond precision)
- **Logger:** `main` (from main.py)
- **Level:** `INFO` (informational message)
- **Message:** What happened

### Log Levels
- **INFO:** Normal operations, tracking flow
- **WARNING:** Something unusual, but not an error
- **ERROR:** Something went wrong
- **DEBUG:** Detailed information for debugging

---

## 🎯 Testing Your Backend

### Test 1: Health Check
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/health"
```
**Expected:** Server status

### Test 2: Chat with Different Intents
```powershell
# Style Advice
$body = @{ message = "What should I wear to a wedding?" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method Post -Body $body -ContentType "application/json"

# Product Search
$body = @{ message = "Find me blue jeans" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method Post -Body $body -ContentType "application/json"

# Help
$body = @{ message = "What can you help me with?" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method Post -Body $body -ContentType "application/json"
```

### Test 3: API Documentation
Visit in browser:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 🐛 Common Issues & Solutions

### Issue: Port Already in Use
**Error:** `Address already in use`
**Solution:** Change port in main.py or kill existing process

### Issue: CORS Error from Frontend
**Error:** `CORS policy blocked`
**Solution:** Check CORS middleware configuration in main.py

### Issue: Import Error
**Error:** `ModuleNotFoundError: No module named 'fastapi'`
**Solution:** Activate virtual environment and install requirements

### Issue: 422 Validation Error
**Error:** `Unprocessable Entity`
**Solution:** Check request body matches UserRequest model

---

## 📚 Related Files

- **main.py:** FastAPI application and endpoints
- **orchestration/input_handler.py:** Request processing logic
- **requirements.txt:** Python dependencies
- **.env.example:** Configuration template
- **README.md:** Setup and usage instructions

---

## ✨ Summary

Your backend successfully:
1. ✅ Starts a FastAPI server on port 8000
2. ✅ Receives HTTP requests from frontend
3. ✅ Validates incoming data
4. ✅ Detects user intent from messages
5. ✅ Structures data for processing
6. ✅ Returns formatted responses
7. ✅ Logs all operations for debugging

The system is ready to connect with your React Native frontend and can be extended with AI agents for style advice and product recommendations! 🚀
