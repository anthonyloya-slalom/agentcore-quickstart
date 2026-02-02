# 🎨 Updated UI - Neobrutalism Design

## What's New

The UI has been completely redesigned with:
- **Clean, modern layout** inspired by the reference image
- **Neobrutalism design** with bold borders and shadows
- **Tabler Icons** throughout
- **Left sidebar** with store selector
- **Card-based** suggestion interface
- **Improved chat** experience

## 🚀 How to Run

### First Time Setup

**Terminal 1 - API Server:**
```bash
source .venv/bin/activate
python api_server.py
```

**Terminal 2 - React UI:**
```bash
cd frontend

# Install new dependencies (includes Tabler Icons)
npm install

# Start the app
npm start
```

The app will open at http://localhost:3000

## 🎨 Design Features

### Neobrutalism Elements
- ✅ **Bold 3px black borders** on all elements
- ✅ **Hard drop shadows** (4px-6px offset)
- ✅ **No border radius** (sharp corners)
- ✅ **High contrast** colors
- ✅ **Thick, weighted fonts** (700-900)
- ✅ **Button press effects** (shadow moves on click)
- ✅ **Bright accent colors** (yellow cards, purple avatars)

### Layout
- ✅ **Left sidebar** (260px) with:
  - Skechers AI branding
  - New Chat button
  - Store selector dropdown
  - Store location info
  - API status indicator
  - Settings button
  - User profile card

- ✅ **Main content area** with:
  - Welcome screen with greeting
  - 4 suggestion cards (grid layout)
  - Large input area at bottom
  - Quick prompt pills

- ✅ **Chat view** with:
  - Message bubbles with bold borders
  - User messages (yellow background)
  - Assistant messages (white background)
  - Avatars with borders and shadows
  - Typing indicator

### Icons (Tabler)
- IconPackage - Inventory
- IconSearch - Product search
- IconStar - Reviews
- IconTrendingUp - Upsell/cross-sell
- IconPlus - New chat
- IconSettings - Settings
- IconUser - User profile
- IconBuildingStore - Store info
- IconArrowUp - Send message

## 🎯 Try It Out

### 1. Welcome Screen
When you first load, you'll see:
- Big bold title: "HI, STORE ASSOCIATE!"
- 4 colorful suggestion cards with icons
- Each card has a shadow that moves when you hover
- Click any card to start a chat

### 2. Sidebar Features
- Click "New Chat" to reset (bold black button with shadow)
- Change stores with dropdown (has neobrutalist border/shadow)
- See connection status (green dot for connected)
- User profile at bottom with avatar

### 3. Chat Interface
- Type or click suggestions
- Messages have bold borders and shadows
- User messages are yellow
- Assistant messages are white with purple avatar
- Press effects on all buttons

### 4. Interactive Elements
**All buttons have the neobrutalist effect:**
- Default: `box-shadow: 4px 4px 0 0 #000`
- Hover: Translate(2px, 2px), `box-shadow: 2px 2px`
- Active: Translate(4px, 4px), `box-shadow: none`

## 🎨 Color Palette

```
Backgrounds:
- #fff (white) - Cards, messages
- #f8f9fa (light gray) - Main background
- #e5e5e5 (gray) - App background
- #f0f0f0 (lighter gray) - Subtle backgrounds

Accents:
- #000 (black) - All borders and text
- #fef08a (yellow) - Card icons
- #fde68a (lighter yellow) - User messages
- #a78bfa (purple) - Assistant avatar
- #4ade80 (green) - Connected status
- #ef4444 (red) - Error status

Borders:
- All borders are 2-3px solid #000
- No gradients
- No blur shadows (only hard offset shadows)
