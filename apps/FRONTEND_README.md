# StyleSense Frontend - React Native Chat Interface

## 🎨 Overview

This is a React Native chat interface that connects to the StyleSense AI backend. It provides a beautiful, intuitive UI for users to interact with the AI fashion assistant.

## ✨ Features

- **Real-time Chat Interface** - Send messages and receive AI responses
- **Intent Detection Display** - Visual indicators for detected intents (style_advice, product_search, help)
- **Color-coded Responses** - Different colors for different intent types
- **Loading States** - Visual feedback while waiting for responses
- **Error Handling** - Clear error messages when something goes wrong
- **Responsive Design** - Works on all screen sizes
- **Timestamp Display** - Shows when each message was sent

## 🏗️ Architecture

```
Frontend (React Native)
    ↓
ChatInterface Component
    ↓
Fetch API Request → http://localhost:8000/chat
    ↓
Backend (FastAPI)
    ↓
Input Handler
    ↓
Response with Intent & Data
    ↓
Display in Chat UI
```

## 📱 Components

### ChatInterface.tsx
Main chat component that handles:
- Message display (user and bot messages)
- Input field for user messages
- Sending messages to backend API
- Displaying responses with intent badges
- Error handling and loading states

### App.tsx
Entry point that renders the ChatInterface component

## 🚀 Running the App

### Prerequisites
1. **Backend must be running** on `http://localhost:8000`
2. Node.js and npm installed
3. React Native environment set up

### Start the Development Server

```bash
# Navigate to the apps directory
cd apps

# Start Expo
npm start
# or
npx expo start
```

### Run on Device/Emulator

```bash
# iOS Simulator (Mac only)
npm run ios

# Android Emulator
npm run android

# Web Browser
npm run web
```

## 🔌 API Configuration

The chat interface connects to your FastAPI backend at:
```typescript
const API_URL = 'http://localhost:8000/chat';
```

### For Physical Devices
If testing on a physical device, replace `localhost` with your computer's IP address:
```typescript
const API_URL = 'http://192.168.1.XXX:8000/chat';  // Replace with your IP
```

Find your IP:
- **Windows**: `ipconfig` (look for IPv4)
- **Mac/Linux**: `ifconfig` (look for inet)

## 💬 Chat Interface Features

### Message Types

#### User Messages (Green)
- Right-aligned
- Green background (#4CAF50)
- Contains user's text input

#### Bot Messages (White)
- Left-aligned
- White background
- Includes intent badge
- Shows detected intent with emoji

### Intent Badges

| Intent | Color | Emoji | Description |
|--------|-------|-------|-------------|
| `style_advice` | Pink (#FF6B9D) | 👗 | Fashion and style queries |
| `product_search` | Green (#4CAF50) | 🔍 | Product finding requests |
| `help` | Blue (#2196F3) | ❓ | Help and information |
| `general_query` | Gray (#9E9E9E) | 💬 | General conversations |

### UI Elements

1. **Header**
   - Title: "StyleSense AI"
   - Subtitle: "Fashion Assistant"
   - Green background

2. **Message Area**
   - Scrollable chat history
   - User messages on right (green)
   - Bot messages on left (white)
   - Loading indicator when processing

3. **Input Area**
   - Multi-line text input
   - Send button (disabled when empty)
   - Character limit: 500

4. **Status Bar**
   - Connection indicator
   - Shows "Connected to StyleSense API"

## 📤 API Request Format

```typescript
{
  message: "I'm looking for a summer dress",
  user_id: "user_abc123",
  session_id: "session_456789",
  context: {}
}
```

## 📥 API Response Format

```typescript
{
  status: "success",
  message: "Request processed successfully",
  data: {
    plan: {
      user_message: "I'm looking for a summer dress",
      intent: "style_advice",
      context: {},
      metadata: {
        user_id: "user_abc123",
        session_id: "session_456789",
        timestamp: null
      }
    },
    intent: "style_advice",
    message: "Request received and processed. Intent detected: style_advice",
    next_steps: "Plan is ready for agent orchestration"
  },
  timestamp: "2025-10-31T04:25:54.516964"
}
```

## 🎨 Styling

The app uses a modern, clean design with:
- **Primary Color**: #4CAF50 (Green)
- **Background**: #F5F5F5 (Light Gray)
- **User Bubble**: #4CAF50 (Green)
- **Bot Bubble**: #FFFFFF (White)
- **Font Sizes**: 12px - 24px
- **Border Radius**: 16px for messages

## 🔧 Customization

### Change API URL
Edit `ChatInterface.tsx`:
```typescript
const API_URL = 'YOUR_API_URL_HERE';
```

### Change Colors
Modify the StyleSheet in `ChatInterface.tsx`:
```typescript
header: {
  backgroundColor: '#4CAF50',  // Change header color
},
userBubble: {
  backgroundColor: '#4CAF50',  // Change user message color
},
```

### Change Intent Colors
Modify `getIntentColor()` function:
```typescript
case 'style_advice':
  return '#FF6B9D';  // Change to your preferred color
```

## 🐛 Troubleshooting

### Issue: Cannot connect to backend
**Error**: Network request failed  
**Solution**: 
1. Ensure backend is running on port 8000
2. Check API_URL is correct
3. For physical devices, use computer's IP instead of localhost

### Issue: CORS error
**Error**: CORS policy blocked  
**Solution**: Backend has CORS enabled for all origins (`allow_origins=["*"]`)

### Issue: Timeout
**Error**: Request timeout  
**Solution**: 
1. Check backend is responding
2. Test with: `curl http://localhost:8000/health`
3. Increase timeout in fetch options

### Issue: Response not displaying
**Solution**: 
1. Check console for errors
2. Verify response format matches ApiResponse interface
3. Check backend logs for successful response

## 📱 Screenshots Description

The interface includes:
- Clean, modern header with green background
- Scrollable message area
- User messages aligned right in green bubbles
- Bot messages aligned left in white bubbles with intent badges
- Input field at bottom with send button
- Connection status indicator

## 🔮 Future Enhancements

- [ ] Voice input support
- [ ] Image upload for style analysis
- [ ] Chat history persistence
- [ ] User authentication
- [ ] Push notifications
- [ ] Typing indicators
- [ ] Message reactions
- [ ] Share functionality
- [ ] Dark mode support

## 📚 Related Files

- **ChatInterface.tsx** - Main chat component
- **App.tsx** - Entry point
- **Backend main.py** - API server
- **Backend input_handler.py** - Request processing

## 🤝 Integration with Backend

The frontend seamlessly integrates with your FastAPI backend:

1. User types message in chat
2. App sends POST request to `/chat` endpoint
3. Backend validates and processes request
4. Input handler detects intent
5. Response sent back to frontend
6. Frontend displays message with intent badge
7. User sees styled, categorized response

## ✅ Testing

### Test Messages

Try these messages to see different intents:

```typescript
// Style Advice
"What should I wear to a wedding?"
"Help me pick an outfit for a beach party"
"Fashion advice for summer"

// Product Search  
"Find me blue jeans"
"Show me summer dresses"
"I need black shoes"

// Help
"What can you do?"
"Help me"
"What features do you have?"

// General
"Hello"
"Thank you"
"How are you?"
```

### Expected Behavior

Each message should:
1. Appear in chat as user message (green, right-aligned)
2. Show loading indicator
3. Display bot response (white, left-aligned)
4. Show intent badge with appropriate color and emoji
5. Display timestamp

## 🎯 Success Criteria

✅ App connects to backend  
✅ Messages send and receive  
✅ Intents are detected and displayed  
✅ UI is responsive and clean  
✅ Errors are handled gracefully  
✅ Loading states are shown  
✅ Connection status is visible  

## 📞 Support

For issues or questions:
1. Check backend is running: `http://localhost:8000/docs`
2. Check backend logs for errors
3. Review HOW_IT_WORKS.md for flow explanation
4. Test API with curl or Postman first

---

**Happy Chatting! 💬✨**
