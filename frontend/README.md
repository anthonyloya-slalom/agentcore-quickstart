# Skechers Retail Companion - React Frontend

Modern React chat interface for the Skechers Retail Companion AI assistant.

## Quick Start

### Install Dependencies
```bash
npm install
```

### Start Development Server
```bash
npm start
```

Opens at http://localhost:3000

## Features

- 💬 Real-time chat with AI assistant
- 🏪 Store selection and switching
- 📝 Conversation history
- 🎯 Quick example queries
- 📱 Responsive design
- ✨ Markdown message formatting
- 💡 Typing indicators

## Tech Stack

- **React 18** - UI framework
- **Axios** - HTTP client
- **React Markdown** - Message formatting
- **CSS3** - Styling (no frameworks)

## Project Structure

```
src/
├── App.js                 # Main app component
├── components/
│   ├── ChatInterface.js   # Chat container
│   ├── MessageList.js     # Message display
│   ├── MessageInput.js    # Input field
│   └── StoreSelector.js   # Store dropdown
├── services/
│   └── api.js            # API client
└── styles/               # CSS files
```

## API Configuration

Default API URL: `http://localhost:5000/api`

To change, set environment variable:
```bash
REACT_APP_API_URL=https://your-api.com/api npm start
```

## Build for Production

```bash
npm run build
```

Outputs to `build/` directory.

## Scripts

- `npm start` - Development server
- `npm build` - Production build
- `npm test` - Run tests
- `npm eject` - Eject from Create React App

## Environment Variables

- `REACT_APP_API_URL` - Backend API base URL

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
