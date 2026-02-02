import React from 'react';
import './StoreSelector.css';

function StoreSelector({ stores, selectedStore, onStoreChange }) {
  return (
    <div className="store-selector">
      <label htmlFor="store-select">Store:</label>
      <select
        id="store-select"
        value={selectedStore}
        onChange={(e) => onStoreChange(e.target.value)}
        className="store-select"
      >
        {stores.map(store => (
          <option key={store.id} value={store.id}>
            {store.name}
          </option>
        ))}
      </select>
    </div>
  );
}

export default StoreSelector;
