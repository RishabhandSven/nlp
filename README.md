# README for Pregnancy Voice Assistant

## Project Overview
The Pregnancy Voice Assistant is a multilingual voice-first conversational assistant designed to provide pregnancy-specific nutrition advice. It leverages advanced speech recognition and synthesis technologies, along with AI-driven contextual responses, to support users throughout their pregnancy journey.

## Features
- **Multilingual Support**: Understands and responds in English, Hindi, Kannada, and Bengali.
- **Speech Recognition**: Utilizes the Vosk API for offline speech-to-text capabilities.
- **Text-to-Speech**: Employs gTTS for generating speech output in multiple languages.
- **AI Integration**: Incorporates the HelpMumHQ/MamaBot-Llama model for personalized pregnancy advice.
- **API Integrations**: Fetches trimester-specific advice from the NHS Pregnancy API and provides symptom-based health guidance through the Infermedica API.
- **Offline Support**: Caches responses and supports offline functionality for uninterrupted user experience.

## Technology Stack
- **Programming Language**: Python 3.8+
- **Speech-to-Text**: Vosk API
- **Text-to-Speech**: gTTS
- **AI Model**: Hugging Face Transformers (MamaBot-Llama)
- **Web Framework**: Flask
- **APIs**: NHS Pregnancy API, Infermedica API

## Project Structure
```
pregnancy-voice-assistant
├── src
│   ├── stt
│   │   └── vosk_stt.py
│   ├── tts
│   │   └── gtts_engine.py
│   ├── ai
│   │   └── mama_bot.py
│   ├── api
│   │   └── app.py
│   ├── integrations
│   │   ├── nhs_api.py
│   │   └── infermedica.py
│   ├── orchestrator.py
│   └── utils
│       └── language_utils.py
├── tests
│   ├── test_vosk_stt.py
│   ├── test_gtts_engine.py
│   ├── test_mama_bot.py
│   └── test_api_endpoints.py
├── requirements.txt
├── .env.example
├── pyproject.toml
├── setup.cfg
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/pregnancy-voice-assistant.git
   cd pregnancy-voice-assistant
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables by copying `.env.example` to `.env` and filling in the necessary values.

## Usage
To start the Flask server, run:
```
python src/api/app.py
```

You can then access the API endpoints at `http://localhost:5000/chat` and `http://localhost:5000/voice-chat`.

## Testing
To run the unit tests, use:
```
pytest tests/
```

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments
- Vosk API for speech recognition
- gTTS for text-to-speech functionality
- Hugging Face for the AI model
- NHS and Infermedica for their APIs providing valuable health information

For more information, please refer to the documentation within each module.