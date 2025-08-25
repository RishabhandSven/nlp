import unittest
from src.ai.mama_bot import MamaBot

class TestMamaBot(unittest.TestCase):
    def setUp(self):
        self.bot = MamaBot()

    def test_load_model(self):
        self.assertIsNotNone(self.bot.model, "Model should be loaded successfully.")

    def test_generate_response(self):
        user_input = "What should I eat during my first trimester?"
        response = self.bot.generate_response(user_input)
        self.assertIsInstance(response, str, "Response should be a string.")
        self.assertGreater(len(response), 0, "Response should not be empty.")

    def test_handle_conversation_state(self):
        self.bot.handle_conversation_state("user_id_1", "What are the symptoms of pregnancy?")
        self.assertIn("user_id_1", self.bot.conversation_state, "User should be in conversation state.")

    def test_fallback_response(self):
        user_input = "Invalid input that the model cannot understand."
        response = self.bot.generate_response(user_input)
        self.assertEqual(response, "I'm sorry, I didn't understand that. Can you please rephrase?", 
                         "Fallback response should be returned for unrecognized input.")

if __name__ == '__main__':
    unittest.main()