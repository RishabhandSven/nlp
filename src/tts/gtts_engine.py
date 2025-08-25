class GTTSEngine:
    def __init__(self, lang='en'):
        """
        Initializes the GTTSEngine with the specified language.
        :param lang: Language code for speech synthesis (default is English).
        """
        from gtts import gTTS
        import os
        import playsound

        self.lang = lang
        self.gtts = gTTS
        self.playsound = playsound
        self.audio_file = "output.mp3"

    def generate_speech(self, text):
        """
        Generates speech from the provided text and saves it to an audio file.
        :param text: The text to convert to speech.
        """
        try:
            tts = self.gtts(text=text, lang=self.lang, slow=False)
            tts.save(self.audio_file)
        except Exception as e:
            print(f"Error generating speech: {e}")

    def play_audio(self):
        """
        Plays the generated audio file.
        """
        try:
            self.playsound(self.audio_file)
        except Exception as e:
            print(f"Error playing audio: {e}")

    def set_language(self, lang):
        """
        Sets the language for speech synthesis.
        :param lang: Language code to set.
        """
        self.lang = lang

    def clear_audio(self):
        """
        Clears the generated audio file.
        """
        if os.path.exists(self.audio_file):
            os.remove(self.audio_file)