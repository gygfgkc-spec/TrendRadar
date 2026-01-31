import os
import sys
import json
import requests
import time

def verify_feishu_webhook(webhook_url=None):
    """
    Verifies the Feishu Webhook connection by sending a test message.
    """
    # 1. Get Webhook URL
    if not webhook_url:
        webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")

    if not webhook_url:
        print("❌ Error: FEISHU_WEBHOOK_URL is not provided.")
        print("Usage: python verify_feishu.py [WEBHOOK_URL]")
        print("Or set the FEISHU_WEBHOOK_URL environment variable.")
        return False

    print(f"Testing Feishu Webhook: {webhook_url[:30]}...")

    # 2. Prepare Payload
    # Using the same format as trendradar/notification/senders.py
    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ Feishu Webhook Verification Successful!\n\nThis is a test message from your Beauty Industry Intelligence Radar."
        }
    }

    headers = {"Content-Type": "application/json"}

    # 3. Send Request
    try:
        print("Sending request...")
        response = requests.post(webhook_url, headers=headers, json=payload, timeout=10)

        # 4. Analyze Response
        if response.status_code == 200:
            result = response.json()
            # Feishu usually returns code=0 or StatusCode=0 for success
            if result.get("code") == 0 or result.get("StatusCode") == 0:
                print("✅ SUCCESS: Message sent successfully!")
                print("Response:", json.dumps(result, ensure_ascii=False))
                return True
            else:
                print(f"❌ FAILED: Feishu API returned an error.")
                print("Response:", json.dumps(result, ensure_ascii=False))

                # Check for common error: "robot not published"
                if result.get("code") == 19001 or "param invalid" in str(result).lower():
                     print("\n⚠️  TIP: Please check if you have clicked 'Publish' (发布) in the Feishu Robot settings.")
                return False
        else:
            print(f"❌ FAILED: HTTP {response.status_code}")
            print("Response:", response.text)
            return False

    except Exception as e:
        print(f"❌ ERROR: Exception occurred while sending request.")
        print(f"Details: {e}")
        return False

if __name__ == "__main__":
    url = None
    if len(sys.argv) > 1:
        url = sys.argv[1]

    verify_feishu_webhook(url)
