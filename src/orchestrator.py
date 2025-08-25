class VoiceAssistantOrchestrator:
    def __init__(self, stt_engine, tts_engine, ai_engine):
        """
        Initializes the VoiceAssistantOrchestrator with STT, TTS, and AI engines.
        
        :param stt_engine: Instance of the speech-to-text engine.
        :param tts_engine: Instance of the text-to-speech engine.
        :param ai_engine: Instance of the AI engine for generating responses.
        """
        self.stt_engine = stt_engine
        self.tts_engine = tts_engine
        self.ai_engine = ai_engine
        self.conversation_state = {}

    async def listen_and_respond(self):
        """
        Continuously listens for user input, processes it, and responds until the user says goodbye.
        """
        while True:
            try:
                # Listen for audio input and transcribe it to text
                user_input = await self.stt_engine.transcribe_audio()
                if user_input.lower() in ["goodbye", "exit", "quit"]:
                    self.tts_engine.speak("Goodbye! Take care!")
                    break

                # Generate a response using the AI engine
                response = self.ai_engine.generate_response(user_input, self.conversation_state)

                # Speak the response using the TTS engine
                self.tts_engine.speak(response)

            except Exception as e:
                # Handle any errors that occur during processing
                self.tts_engine.speak("I'm sorry, I didn't catch that. Can you please repeat?")
                print(f"Error: {e}")

    def reset_conversation(self):
        """
        Resets the conversation state for a new session.
        """
        self.conversation_state = {}
        self.tts_engine.speak("Let's start fresh! How can I assist you today?")
