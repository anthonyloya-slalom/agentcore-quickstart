import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import ChatInterface from './components/ChatInterface';
import ToolsPanel from './components/ToolsPanel';
import { getStores, getHealth } from './services/api';
import './App.css';

function App() {
  const [selectedStore, setSelectedStore] = useState('STORE-001');
  const [stores, setStores] = useState([]);
  const [apiStatus, setApiStatus] = useState('checking');
  const [chatStarted, setChatStarted] = useState(false);
  const [toolsPanelOpen, setToolsPanelOpen] = useState(false);

  useEffect(() => {
    console.log('🔵 [App] Component mounted, checking API...');

    // Load stores
    getStores().then(data => {
      console.log('✅ [App] Stores loaded:', data);
      setStores(data.stores);
    }).catch(err => {
      console.error('❌ [App] Failed to load stores:', err);
    });

    // Check API health
    getHealth().then(data => {
      console.log('✅ [App] API Health check success:', data);
      setApiStatus('connected');
    }).catch(err => {
      console.error('❌ [App] API Health check failed:', err);
      setApiStatus('error');
    });
  }, []);

  return (
    <div className="App">
      <Sidebar
        stores={stores}
        selectedStore={selectedStore}
        onStoreChange={setSelectedStore}
        apiStatus={apiStatus}
        onNewChat={() => setChatStarted(false)}
        onViewTools={() => setToolsPanelOpen(true)}
      />

      <main className="App-main">
        <ChatInterface
          storeId={selectedStore}
          chatStarted={chatStarted}
          onChatStart={() => setChatStarted(true)}
        />
      </main>

      <ToolsPanel
        isOpen={toolsPanelOpen}
        onClose={() => setToolsPanelOpen(false)}
      />
    </div>
  );
}

export default App;
