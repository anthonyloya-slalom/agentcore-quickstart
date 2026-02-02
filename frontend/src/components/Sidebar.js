import React from 'react';
import {
  IconPlus,
  IconSettings,
  IconUser,
  IconBuildingStore,
  IconTool
} from '@tabler/icons-react';
import './Sidebar.css';

function Sidebar({ stores, selectedStore, onStoreChange, apiStatus, onNewChat, onViewTools }) {
  const currentStore = stores.find(s => s.id === selectedStore);

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <div className="brand">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
            <path d="M12 2L2 7L12 12L22 7L12 2Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            <path d="M2 17L12 22L22 17" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            <path d="M2 12L12 17L22 12" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
          </svg>
          <span className="brand-name">Skechers AI</span>
        </div>
      </div>

      <div className="sidebar-content">
        <button className="new-chat-btn" onClick={onNewChat}>
          <IconPlus size={18} />
          <span>New Chat</span>
        </button>

        <div className="workspace-section">
          <div className="section-label">Store</div>
          <select
            className="store-select"
            value={selectedStore}
            onChange={(e) => onStoreChange(e.target.value)}
          >
            {stores.map(store => (
              <option key={store.id} value={store.id}>
                {store.name}
              </option>
            ))}
          </select>

          {currentStore && (
            <div className="store-info">
              <IconBuildingStore size={16} />
              <span>{currentStore.location}</span>
            </div>
          )}
        </div>

        <button className="view-tools-btn" onClick={onViewTools}>
          <IconTool size={18} />
          <span>View Tools</span>
        </button>

        <div className="api-status-indicator">
          <span className={`status-dot ${apiStatus}`}></span>
          <span className="status-text">
            {apiStatus === 'connected' ? 'Connected' :
             apiStatus === 'error' ? 'Disconnected' : 'Connecting...'}
          </span>
        </div>
      </div>

      <div className="sidebar-footer">
        <button className="sidebar-btn">
          <IconSettings size={20} />
          <span>Settings</span>
        </button>

        <div className="user-profile">
          <div className="user-avatar">
            <IconUser size={18} />
          </div>
          <div className="user-info">
            <div className="user-name">Store Associate</div>
            <div className="user-role">Assistant</div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Sidebar;
