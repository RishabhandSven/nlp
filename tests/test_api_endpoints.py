import unittest
from src.api.app import app

class ApiEndpointsTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_chat_endpoint(self):
        response = self.app.post('/chat', json={'message': 'What should I eat during pregnancy?'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('response', response.get_json())

    def test_voice_chat_endpoint(self):
        response = self.app.post('/voice-chat', json={'audio': 'base64_encoded_audio_data'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('response', response.get_json())

    def test_invalid_chat_request(self):
        response = self.app.post('/chat', json={})
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.get_json())

    def test_invalid_voice_chat_request(self):
        response = self.app.post('/voice-chat', json={})
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.get_json())

if __name__ == '__main__':
    unittest.main()