from flask import Flask, send_file, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from chatbot import Chatbot

load_dotenv()
app = Flask(__name__)
CORS(app)
groq_api_key = os.getenv('GROQ_API_KEY')
chatbot = Chatbot(groq_api_key=groq_api_key)
SUPPORTED_LANGUAGES = ['en', 'es', 'fr', 'de', 'it', 'ja', 'zh', 'hi']

@app.route('/')
def home():
    return send_file('../frontend/index.html')

@app.route('/api/chat/new', methods=['POST'])
def create_chat():
    chat_id = os.urandom(8).hex()
    chatbot.reset_history()
    return jsonify({'id': chat_id, 'title': 'New Chat'})

@app.route('/api/chat/message', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    chat_id = data.get('chatId')
    if not user_message:
        return jsonify({'error': 'No message'}), 400
    try:
        return jsonify({'response': chatbot.get_response(user_message)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat/language', methods=['POST'])
def change_language():
    language = request.json.get('language')
    chatbot.set_language(language)
    return jsonify({'success': True})

@app.route('/api/chat/feedback', methods=['POST'])
def submit_feedback():
    return jsonify({'success': True, 'message': 'Thank you!'})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True)
