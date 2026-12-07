from unittest import mock

from django.test import SimpleTestCase

from . import services


class GeminiChatBackupTests(SimpleTestCase):
    def test_chat_uses_gemini_when_groq_is_missing(self):
        reply = mock.Mock()
        reply.json.return_value = {'candidates': [{'content': {'parts': [{'text': 'Do squats.'}]}}]}
        with mock.patch.object(services, 'get_groq_client', return_value=None), \
                mock.patch.dict('os.environ', {'GEMINI_API_KEY': 'test-key'}), \
                mock.patch.object(services.httpx, 'post', return_value=reply) as post:
            out = services.build_rag_response('leg workout?', {'profile': {}, 'recent': {}})

        self.assertEqual(out['answer'], 'Do squats.')
        self.assertIn(':generateContent', post.call_args.args[0])
        self.assertEqual(post.call_args.kwargs['json']['contents'][-1]['role'], 'user')

    def test_no_keys_returns_none(self):
        with mock.patch.object(services, 'get_groq_client', return_value=None), \
                mock.patch.dict('os.environ', {'GEMINI_API_KEY': ''}):
            self.assertIsNone(services.groq_chat_completion([{'role': 'user', 'content': 'hi'}]))
