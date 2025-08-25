import unittest
from src.tts.gtts_engine import GTTSEngine

class TestGTTSEngine(unittest.TestCase):
    def setUp(self):
        self.gtts_engine = GTTSEngine()

    def test_initialize_engine(self):
        self.assertIsNotNone(self.gtts_engine.engine)

    def test_generate_speech(self):
        text = "Hello, this is a test."
        result = self.gtts_engine.generate_speech(text)
        self.assertTrue(result)

    def test_play_audio(self):
        text = "This is a test for audio playback."
        self.gtts_engine.generate_speech(text)
        result = self.gtts_engine.play_audio()
        self.assertTrue(result)

    def test_multilingual_support(self):
        text = "नमस्ते, यह एक परीक्षण है।"  # "Hello, this is a test." in Hindi
        result = self.gtts_engine.generate_speech(text, lang='hi')
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()