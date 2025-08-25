class VoskSTT:
    def __init__(self, model_path: str):
        """
        Initializes the VoskSTT class with the specified model path.
        
        :param model_path: Path to the Vosk model directory.
        """
        import vosk
        import wave
        import json
        import pyaudio
        
        self.model_path = model_path
        self.model = None
        self.recognizer = None
        self.audio = None

        self.load_model()

    def load_model(self):
        """
        Loads the Vosk model for speech recognition.
        """
        if not self.model:
            self.model = vosk.Model(self.model_path)
            self.recognizer = vosk.KaldiRecognizer(self.model, 16000)

    def start_microphone_stream(self):
        """
        Starts the microphone stream for audio input.
        """
        self.audio = pyaudio.PyAudio()
        stream = self.audio.open(format=pyaudio.paInt16,
                                  channels=1,
                                  rate=16000,
                                  input=True,
                                  frames_per_buffer=8000)
        stream.start_stream()

        print("Listening...")

        while True:
            data = stream.read(4000, exception_on_overflow=False)
            if self.recognizer.AcceptWaveform(data):
                result = json.loads(self.recognizer.Result())
                print("Recognized:", result['text'])
            else:
                partial_result = json.loads(self.recognizer.PartialResult())
                print("Partial:", partial_result['partial'])

    def stop_microphone_stream(self):
        """
        Stops the microphone stream and cleans up resources.
        """
        if self.audio:
            self.audio.terminate()
            self.audio = None
            print("Microphone stream stopped.")

    def transcribe_audio(self):
        """
        Main method to handle audio transcription.
        """
        try:
            self.start_microphone_stream()
        except Exception as e:
            print("Error during transcription:", str(e))
            self.stop_microphone_stream()