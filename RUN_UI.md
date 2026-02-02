# 🚀 Quick Start Guide - Run the UI Locally

## Option 1: Automated Start (Easiest)

### Single Command:
```bash
./START_UI.sh
```

This will:
1. Check dependencies
2. Install npm packages if needed
3. Start Flask API (port 5000)
4. Start React UI (port 3000)
5. Open browser automatically

Press `Ctrl+C` to stop both servers.

---

## Option 2: Manual Start (More Control)

### Step 1: Start Flask API

**Terminal 1:**
```bash
# Activate virtual environment
source .venv/bin/activate

# Start API server
python api_server.py
```

You'll see:
```
🏪 SKECHERS RETAIL COMPANION - API SERVER
============================================================
✅ API Server starting...
🔌 API Endpoints:
   POST   http://localhost:5000/api/chat
   GET    http://localhost:5000/api/health
```

### Step 2: Start React Frontend

**Terminal 2:**
```bash
# Navigate to frontend
cd frontend

# Install dependencies (first time only)
npm install

# Start React
npm start
```

Browser opens automatically at http://localhost:3000

---

## ✅ Verify Everything Works

### 1. Check API
Open: http://localhost:5000/api/health

Should see:
```json
{
  "status": "healthy",
  "agent": "skechers-retail-companion",
  "version": "1.0.0"
}
```

### 2. Check UI
Open: http://localhost:3000

You should see:
- Skechers header with logo
- Store selector dropdown
- Chat interface
- Example query buttons
- Message input field

### 3. Test a Query

Click **"Do we have Go Walk 6 in size 9?"** or type it manually.

You should get a response showing inventory availability!

---

## 🎯 What to Demo

### Inventory Check
```
"Do we have Go Walk 6 in size 9?"
"What's in the backroom?"
"Check inventory for SKU-216011"
```

### Product Search
```
"Show me running shoes"
"Tell me about the Max Cushioning Elite"
"What work shoes do we have?"
```

### Customer Reviews
```
"What do customers say about the D'Lites?"
"Are the Go Walk shoes true to size?"
```

### Recommendations
```
"Customer is looking at the Go Walk 6, any upsell opportunities?"
"What pairs well with work shoes?"
"Suggest a bundle with SKU-216011"
```

### Store Switching
- Use the dropdown to switch between stores
- Each store has different inventory
- Try the same query in different stores

---

## 🔧 Troubleshooting

### Port 5000 Already in Use
```bash
# Kill the process
lsof -ti:5000 | xargs kill -9
```

### Port 3000 Already in Use
React will offer port 3001 automatically, or:
```bash
PORT=3001 npm start
```

### npm Command Not Found
Install Node.js from https://nodejs.org/

### Flask Not Installed
```bash
pip install flask flask-cors
```

### React Won't Start
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

### API Returns Errors
Check that:
1. Virtual environment is activated
2. All Python dependencies installed: `pip install -r requirements.txt`
3. Both `api_server.py` and `retail_agent_simple.py` exist

---

## 📊 System Requirements

- **Python**: 3.13+ ✅ (you have this)
- **Node.js**: 18+ (download from nodejs.org)
- **RAM**: 2GB minimum
- **Disk**: 500MB for node_modules

---

## 🎨 UI Features

### Chat Interface
- Real-time messaging
- Markdown formatting (bold, lists, etc.)
- Timestamps on all messages
- Smooth scrolling
- Typing indicators

### Store Management
- 4 mock stores to choose from
- Store-specific inventory
- Easy switching via dropdown

### User Experience
- Example queries for quick start
- Clear chat button
- Responsive design (works on mobile)
- Professional Skechers branding

---

## 📱 Mobile Testing

Resize your browser or use DevTools (F12) to test mobile view:
- Portrait mode: Optimized layout
- Landscape mode: Full features
- Touch-friendly buttons and inputs

---

## 🚢 Production Deployment (Future)

### Build React for Production
```bash
cd frontend
npm run build
```

### Serve with Production Server
```bash
# Install serve
npm install -g serve

# Serve the build
serve -s build -p 3000
```

### Deploy Flask API
```bash
# Install gunicorn
pip install gunicorn

# Run production server
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

---

## 💡 Tips

### Keep Terminals Open
Both servers need to run continuously. Don't close the terminal windows!

### Hot Reload
- Python: API reloads automatically when you edit `.py` files
- React: UI reloads automatically when you edit components

### Clear Cache
If things seem broken, try:
```bash
# React
cd frontend
rm -rf node_modules package-lock.json
npm install

# Python
pip install --force-reinstall -r requirements.txt
```

### Check Logs
- Flask logs appear in Terminal 1
- React logs appear in Terminal 2
- Browser errors: Open DevTools (F12) → Console tab

---

## ✨ Ready to Demo!

Your Skechers Retail Companion is now running with a beautiful web interface!

**API**: http://localhost:5000
**UI**: http://localhost:3000

Try asking the AI assistant anything about inventory, products, or recommendations!

---

**Need help?** Check `UI_SETUP.md` for detailed troubleshooting.
