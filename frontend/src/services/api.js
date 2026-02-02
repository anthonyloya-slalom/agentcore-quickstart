import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5001/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const sendMessage = async (message, storeId, sessionId = null) => {
  console.log('🔵 [API] Sending message:', { message, storeId, sessionId });
  console.log('🔵 [API] API Base URL:', API_BASE_URL);

  try {
    const response = await api.post('/chat', {
      message,
      store_id: storeId,
      session_id: sessionId,
    });
    console.log('✅ [API] Response received:', response.data);
    return response.data;
  } catch (error) {
    console.error('❌ [API] Error sending message:', error);
    console.error('❌ [API] Error details:', error.response?.data);
    throw error;
  }
};

export const getHistory = async (sessionId) => {
  const response = await api.get(`/history/${sessionId}`);
  return response.data;
};

export const clearHistory = async (sessionId) => {
  const response = await api.delete(`/clear/${sessionId}`);
  return response.data;
};

export const getStores = async () => {
  const response = await api.get('/stores');
  return response.data;
};

export const getHealth = async () => {
  console.log('🔵 [API] Checking health at:', API_BASE_URL + '/health');
  try {
    const response = await api.get('/health');
    console.log('✅ [API] Health check response:', response.data);
    return response.data;
  } catch (error) {
    console.error('❌ [API] Health check failed:', error);
    console.error('❌ [API] Error details:', error.message);
    throw error;
  }
};

export default api;
