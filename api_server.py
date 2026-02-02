"""
Flask API server for Skechers Retail Companion
Run with: python api_server.py
API will be available at: http://localhost:5000
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
from datetime import datetime

# Import the retail agent
from retail_agent_simple import invoke

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Store conversation history in memory (for demo)
conversations = {}


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Handle chat requests

    Request JSON:
    {
        "message": "user message",
        "store_id": "STORE-001",
        "session_id": "optional-session-id"
    }

    Response JSON:
    {
        "response": "agent response",
        "store_id": "STORE-001",
        "session_id": "session-id",
        "timestamp": "2026-01-29T10:30:00"
    }
    """
    try:
        data = request.json
        print(f"\n🔵 [API] Received chat request: {data}")

        message = data.get('message', '')
        store_id = data.get('store_id', 'STORE-001')
        session_id = data.get('session_id') or str(uuid.uuid4())

        print(f"🔵 [API] Message: {message}")
        print(f"🔵 [API] Store: {store_id}, Session: {session_id}")

        if not message:
            print("❌ [API] No message provided")
            return jsonify({'error': 'No message provided'}), 400

        # Call the agent
        print("🔵 [API] Calling agent...")
        result = invoke({
            'prompt': message,
            'store_id': store_id,
            'session_id': session_id
        })
        result_text = str(result.get('result', ''))[:100]
        print(f"✅ [API] Agent response received: {result_text}...")

        # Store in conversation history
        if session_id not in conversations:
            conversations[session_id] = []

        timestamp = datetime.now().isoformat()

        conversations[session_id].append({
            'role': 'user',
            'message': message,
            'timestamp': timestamp
        })
        conversations[session_id].append({
            'role': 'assistant',
            'message': result['result'],
            'timestamp': timestamp
        })

        response_data = {
            'response': result['result'],
            'store_id': store_id,
            'session_id': session_id,
            'timestamp': timestamp
        }
        print(f"✅ [API] Sending response back to client")
        return jsonify(response_data)

    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        print(f"❌ [API] Error occurred: {str(e)}")
        print(f"❌ [API] Traceback:\n{error_trace}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/history/<session_id>', methods=['GET'])
def get_history(session_id):
    """Get conversation history for a session"""
    return jsonify({
        'history': conversations.get(session_id, []),
        'session_id': session_id
    })


@app.route('/api/sessions', methods=['GET'])
def get_sessions():
    """Get all active sessions"""
    sessions = []
    for session_id, messages in conversations.items():
        if messages:
            sessions.append({
                'session_id': session_id,
                'message_count': len(messages),
                'last_message': messages[-1]['timestamp'] if messages else None
            })
    return jsonify({'sessions': sessions})


@app.route('/api/clear/<session_id>', methods=['DELETE'])
def clear_history(session_id):
    """Clear conversation history for a session"""
    if session_id in conversations:
        del conversations[session_id]
    return jsonify({'success': True})


@app.route('/api/stores', methods=['GET'])
def get_stores():
    """Get list of stores (mock data for demo)"""
    stores = [
        {'id': 'STORE-001', 'name': 'Skechers - Downtown LA', 'location': 'Los Angeles, CA'},
        {'id': 'STORE-002', 'name': 'Skechers - Manhattan Beach', 'location': 'Manhattan Beach, CA'},
        {'id': 'STORE-003', 'name': 'Skechers - San Francisco', 'location': 'San Francisco, CA'},
        {'id': 'STORE-004', 'name': 'Skechers - Las Vegas', 'location': 'Las Vegas, NV'},
    ]
    return jsonify({'stores': stores})


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'agent': 'skechers-retail-companion',
        'version': '1.0.0',
        'sessions': len(conversations)
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🏪 SKECHERS RETAIL COMPANION - API SERVER")
    print("="*60)
    print("\n✅ API Server starting...")
    print("\n🔌 API Endpoints:")
    print("   POST   http://localhost:5001/api/chat")
    print("   GET    http://localhost:5001/api/health")
    print("   GET    http://localhost:5001/api/stores")
    print("   GET    http://localhost:5001/api/sessions")
    print("\n⚠️  Press Ctrl+C to stop")
    print("="*60 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5001)
