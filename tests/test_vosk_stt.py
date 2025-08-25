import unittest
from src.stt.vosk_stt import VoskSTT

class TestVoskSTT(unittest.TestCase):
    def setUp(self):
        self.vosk_stt = VoskSTT(model_path='path/to/model')

    def test_model_loading(self):
        """Test if the Vosk model loads correctly."""
        self.assertIsNotNone(self.vosk_stt.model, "Model should be loaded successfully.")

    def test_transcription(self):
        """Test transcription of a sample audio input."""
        # Assuming we have a method to simulate audio input for testing
        test_audio_input = 'path/to/test/audio.wav'
        transcription = self.vosk_stt.transcribe(test_audio_input)
        self.assertIsInstance(transcription, str, "Transcription should return a string.")
        self.assertNotEqual(transcription, "", "Transcription should not be empty.")

    def test_microphone_stream(self):
        """Test if the microphone stream starts without errors."""
        try:
            self.vosk_stt.start_microphone_stream()
        except Exception as e:
            self.fail(f"Microphone stream failed to start: {e}")

    def tearDown(self):
        """Clean up resources after tests."""
        self.vosk_stt.stop_microphone_stream()

if __name__ == '__main__':
    unittest.main()