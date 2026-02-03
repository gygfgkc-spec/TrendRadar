import sys
import os
import json
import requests
import argparse

def send_test_message(webhook_url):
    print(f"Testing Feishu Webhook: {webhook_url}")

    headers = {"Content-Type": "application/json"}
    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ TrendRadar: Feishu Webhook test successful!\n\nIf you see this message, your bot configuration is correct."
        }
    }

    try:
        response = requests.post(webhook_url, headers=headers, json=payload, timeout=10)
        print(f"Response Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")

        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 0 or result.get("StatusCode") == 0:
                print("\n✅ Verification SUCCESS: Message sent successfully.")
                return True
            else:
                print(f"\n❌ Verification FAILED: API returned error: {result.get('msg')}")
                return False
        else:
            print(f"\n❌ Verification FAILED: HTTP error {response.status_code}")
            return False

    except Exception as e:
        print(f"\n❌ Verification FAILED: {str(e)}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify Feishu Webhook")
    parser.add_argument("--url", help="Feishu Webhook URL", default=os.environ.get("FEISHU_WEBHOOK_URL"))

    args = parser.parse_args()

    if not args.url:
        print("Error: Webhook URL is required. Provide it via --url argument or FEISHU_WEBHOOK_URL environment variable.")
        sys.exit(1)

    success = send_test_message(args.url)
    sys.exit(0 if success else 1)
