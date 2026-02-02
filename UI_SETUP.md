# Skechers Retail Companion - UI Setup Guide

## 🎨 React + Flask Web Interface

This guide shows you how to run the complete web UI locally.

## 📋 Prerequisites

- **Python 3.13** (already installed)
- **Node.js 18+** and **npm** ([Download here](https://nodejs.org/))
- Virtual environment activated

## 🚀 Quick Start (2 Terminal Windows)

### Terminal 1: Start Flask API Server

```bash
# Make sure you're in the project directory
cd /Users/anthonyisaiahloya/agentcore-quickstart

# Activate virtual environment (if not already active)
source .venv/bin/activate

# Install Flask dependencies
pip install flask flask-cors

# Start the API server
python api_server.py
```

You should see:
```
🏪 SKECHERS RETAIL COMPANION - API SERVER
============================================================
✅ API Server starting...
🔌 API Endpoints:
   POST   http://localhost:5000/api/chat
   GET    http://localhost:5000/api/health
   ...
```

### Terminal 2: Start React Frontend

```bash
# Navigate to frontend directory
cd /Users/anthonyisaiahloya/agentcore-quickstart/frontend

# Install npm dependencies (first time only)
npm install

# Start React development server
npm start
```

The React app will automatically open in your browser at **http://localhost:3000**

## 🎯 What You'll See

### Main Interface
- **Header**: Skechers branding, store selector, API status indicator
- **Chat Area**: Clean message interface with user/assistant messages
- **Example Queries**: Quick-start buttons for common questions
- **Message Input**: Type questions naturally

### Features
- ✅ Real-time chat with AI assistant
- ✅ Store selection (4 mock stores)
- ✅ Conversation history
- ✅ Example query buttons
- ✅ Markdown formatting in responses
- ✅ Typing indicators
- ✅ Clear chat functionality
- ✅ Responsive design (mobile-friendly)

## 📁 Project Structure

```
agentcore-quickstart/
├── api_server.py              # Flask backend (Port 5000)
├── retail_agent_simple.py     # AI agent logic
│
└── frontend/                  # React app (Port 3000)
    ├── package.json
    ├── public/
    │   └── index.html
    └── src/
        ├── App.js             # Main component
        ├── App.css
        ├── components/
        │   ├── ChatInterface.js    # Chat container
        │   ├── MessageList.js      # Message display
        │   ├── MessageInput.js     # Input field
        │   └── StoreSelector.js    # Store dropdown
        └── services/
            └── api.js              # API client
```

## 🧪 Testing the UI

### 1. Check API Health
Open http://localhost:5000/api/health in your browser. You should see:
```json
{
  "status": "healthy",
  "agent": "skechers-retail-companion",
  "version": "1.0.0",
  "sessions": 0
}
```

### 2. Try Example Queries
Click any of the example query buttons:
- "Do we have Go Walk 6 in size 9?"
- "Show me our running shoes"
- "What do customers say about work shoes?"
- "Customer is looking at SKU-216011, any upsell opportunities?"
- "What's in the backroom?"

### 3. Test Upsell Feature
Type: "Customer is interested in the Go Walk 6. Any premium alternatives?"

### 4. Test Cross-sell
Type: "Customer bought work shoes. What else might they like?"

### 5. Switch Stores
Use the store selector dropdown to switch between stores. Each store has its own inventory.

## 🎨 UI Features Explained

### Chat Interface
- **User messages**: Purple gradient background
- **Assistant messages**: White background with green avatar
- **Timestamps**: Shown for each message
- **Markdown support**: Bold, lists, and formatting work automatically

### Example Queries
- Appear when chat is empty
- Click to instantly send that query
- Disappear after first message

### Store Selector
- Dropdown in header
- 4 mock stores available
- Changes affect inventory queries

### API Status Indicator
- **Green pulsing dot**: Connected
- **Red dot**: API offline
- **Gray dot**: Connecting

## 🔧 Customization

### Change API Port
Edit `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = 'http://localhost:YOUR_PORT/api';
```

### Add More Stores
Edit `api_server.py`, find `get_stores()` function and add more stores to the list.

### Modify Colors
Edit `frontend/src/App.css` and component CSS files to change the color scheme.

### Add More Example Queries
Edit `frontend/src/components/ChatInterface.js`, find `EXAMPLE_QUERIES` array.

## 🐛 Troubleshooting

### Port Already in Use

**If port 5000 is busy:**
```bash
# Find and kill the process
lsof -ti:5000 | xargs kill -9

# Or change the port in api_server.py:
app.run(debug=True, host='0.0.0.0', port=5001)
```

**If port 3000 is busy:**
```bash
# React will automatically offer port 3001
# Or set custom port:
PORT=3001 npm start
```

### API Not Connecting

1. Check Flask server is running (Terminal 1)
2. Verify URL in browser: http://localhost:5000/api/health
3. Check browser console for CORS errors
4. Ensure `flask-cors` is installed

### AWS Token Expired

If you see AWS token errors:
1. The agent will still respond, just won't use tools
2. Re-authenticate AWS: `aws sso login` or similar
3. Or use mock data mode (already set up)

### npm Install Fails

```bash
# Clear cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### React Won't Start

```bash
# Make sure you're in frontend directory
cd frontend
pwd  # Should show: .../agentcore-quickstart/frontend

# Check Node version
node --version  # Should be 18+

# Reinstall
rm -rf node_modules
npm install
```

## 📱 Mobile/Responsive Design

The UI is fully responsive:
- **Desktop**: Full chat interface with sidebar
- **Tablet**: Stacked layout
- **Mobile**: Optimized for smaller screens

Test by resizing your browser window.

## 🚢 Deployment

### Build for Production

```bash
cd frontend
npm run build
```

Creates optimized production build in `frontend/build/`

### Serve Production Build

```bash
# Install serve globally
npm install -g serve

# Serve the build
cd frontend
serve -s build -p 3000
```

### Deploy Backend

For production, replace Flask with a production WSGI server:

```bash
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

## 🎯 Next Steps

### For Zipline Integration
1. Build the React app: `npm run build`
2. Host the built files on a web server
3. Embed in Zipline as an iFrame:
   ```html
   <iframe src="https://your-domain.com" width="100%" height="600px"></iframe>
   ```

### For AWS Deployment
1. Deploy Flask API to AWS Lambda or ECS
2. Deploy React build to S3 + CloudFront
3. Update API_BASE_URL in React app
4. Enable CORS on API Gateway

### Add Authentication
1. Implement Okta JWT validation in `api_server.py`
2. Add token to API requests in `frontend/src/services/api.js`
3. Show login screen if not authenticated

## 📊 Performance Tips

### React Optimization
- Messages use React.memo for efficient rendering
- Lazy load old messages if conversation gets very long
- Use virtual scrolling for 100+ messages

### API Optimization
- Add Redis for session storage (replace in-memory dict)
- Implement response caching
- Add rate limiting

## 💡 Development Tips

### Hot Reload
Both servers support hot reload:
- **Flask**: Auto-reloads on Python file changes
- **React**: Auto-reloads on JS/CSS file changes

### Debug Mode
Flask runs in debug mode by default. For production, set:
```python
app.run(debug=False)
```

### React DevTools
Install React DevTools browser extension for better debugging.

### API Testing
Use tools like Postman or curl to test API endpoints:

```bash
# Test chat endpoint
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Do we have Go Walk 6?", "store_id": "STORE-001"}'
```

## 📞 Support

If you encounter issues:
1. Check both terminal windows for error messages
2. Check browser console (F12) for frontend errors
3. Verify all dependencies are installed
4. Ensure ports 3000 and 5000 are available

## ✅ Checklist

Before demoing to Skechers:
- [ ] Flask API running on port 5000
- [ ] React app running on port 3000
- [ ] Can switch between stores
- [ ] Example queries work
- [ ] Chat history persists during session
- [ ] Upsell/cross-sell recommendations work
- [ ] UI looks good on desktop and mobile
- [ ] No console errors

---

**Enjoy your Skechers Retail Companion! 👟**
