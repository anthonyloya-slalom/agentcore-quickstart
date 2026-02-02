"""
Local web server for Skechers Retail Companion UI
Run with: python web_server.py
Then open: http://localhost:5000
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os

# Import the retail agent
from retail_agent_simple import invoke

app = Flask(__name__)
CORS(app)

# Store conversation history in memory (for demo)
# In production, use proper session management
conversations = {}


@app.route('/')
def index():
    """Serve the main chat UI"""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Handle chat requests from the UI

    Request JSON:
    {
        "prompt": "user message",
        "store_id": "STORE-001",
        "session_id": "optional-session-id"
    }

    Response JSON:
    {
        "response": "agent response",
        "store_id": "STORE-001",
        "session_id": "session-id"
    }
    """
    try:
        data = request.json
        prompt = data.get('prompt', '')
        store_id = data.get('store_id', 'STORE-001')
        session_id = data.get('session_id', 'default')

        if not prompt:
            return jsonify({
                'error': 'No prompt provided'
            }), 400

        # Call the agent
        result = invoke({
            'prompt': prompt,
            'store_id': store_id,
            'session_id': session_id
        })

        # Store in conversation history
        if session_id not in conversations:
            conversations[session_id] = []

        conversations[session_id].append({
            'role': 'user',
            'message': prompt
        })
        conversations[session_id].append({
            'role': 'assistant',
            'message': result['result']
        })

        return jsonify({
            'response': result['result'],
            'store_id': store_id,
            'session_id': session_id
        })

    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/api/history/<session_id>', methods=['GET'])
def get_history(session_id):
    """Get conversation history for a session"""
    return jsonify({
        'history': conversations.get(session_id, [])
    })


@app.route('/api/clear/<session_id>', methods=['POST'])
def clear_history(session_id):
    """Clear conversation history for a session"""
    if session_id in conversations:
        del conversations[session_id]
    return jsonify({'success': True})


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'agent': 'skechers-retail-companion',
        'version': '1.0.0'
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🏪 SKECHERS RETAIL COMPANION - WEB UI")
    print("="*60)
    print("\n✅ Server starting...")
    print("\n📱 Open in your browser:")
    print("   http://localhost:5000")
    print("\n⚠️  Press Ctrl+C to stop the server")
    print("="*60 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
