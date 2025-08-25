from flask import Flask, request, jsonify
from src.ai.mama_bot import MamaBot
from src.integrations.nhs_api import NHSAPI
from src.integrations.infermedica import InfermedicaAPI

app = Flask(__name__)

# Initialize the AI engine and integrations
mama_bot = MamaBot()
nhs_api = NHSAPI()
infermedica_api = InfermedicaAPI()

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get('message')
    user_trimester = data.get('trimester')

    if not user_input or not user_trimester:
        return jsonify({'error': 'Invalid input. Please provide a message and trimester.'}), 400

    # Get advice from NHS API based on trimester
    nhs_advice = nhs_api.get_advice(user_trimester)

    # Generate response from MamaBot
    bot_response = mama_bot.generate_response(user_input)

    return jsonify({
        'nhs_advice': nhs_advice,
        'bot_response': bot_response
    })

@app.route('/voice-chat', methods=['POST'])
def voice_chat():
    data = request.json
    audio_input = data.get('audio')

    if not audio_input:
        return jsonify({'error': 'Invalid input. Please provide audio input.'}), 400

    # Process audio input and generate response
    # This will involve STT processing, AI response generation, and TTS output
    # Placeholder for actual implementation
    response = "This is a placeholder response for voice chat."

    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)