import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Ensure the project root is in sys.path
sys.path.append(os.getcwd())

from trendradar.notification.senders import send_to_feishu

class TestFeishuNotification(unittest.TestCase):

    @patch('trendradar.notification.senders.requests.post')
    def test_send_to_feishu_structure(self, mock_post):
        # Mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        # Feishu returns StatusCode: 0 for success
        mock_response.json.return_value = {"StatusCode": 0, "code": 0}
        mock_post.return_value = mock_response

        # Test data
        webhook_url = "https://open.feishu.cn/open-apis/bot/v2/hook/fake-uuid"
        report_data = {"test": "data"}
        report_type = "Daily Summary"

        # Mock split_content_func because it's required argument
        # It should return a list of strings (batches)
        def mock_split(data, channel, update_info, max_bytes, mode, **kwargs):
            return ["This is a test message"]

        # Call function
        result = send_to_feishu(
            webhook_url=webhook_url,
            report_data=report_data,
            report_type=report_type,
            split_content_func=mock_split
        )

        # Assertions
        self.assertTrue(result)
        mock_post.assert_called_once()

        args, kwargs = mock_post.call_args
        self.assertEqual(args[0], webhook_url)

        payload = kwargs['json']
        # Feishu Webhook expects msg_type="text" and content={"text": "..."}
        self.assertEqual(payload['msg_type'], 'text')
        self.assertIn('content', payload)
        self.assertIn('text', payload['content'])
        self.assertEqual(payload['content']['text'], "This is a test message")

        print("\nVerified Feishu payload structure:")
        print(payload)

if __name__ == '__main__':
    unittest.main()
