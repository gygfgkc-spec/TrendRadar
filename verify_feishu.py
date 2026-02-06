import os
import requests
import json
import sys

def verify_feishu():
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")
    if not webhook_url:
        print("❌ Error: FEISHU_WEBHOOK_URL environment variable is not set.")
        sys.exit(1)

    print(f"Testing Feishu Webhook URL: {webhook_url[:10]}...{webhook_url[-5:]}")

    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ Feishu Webhook Verification Test\n\nYour Feishu robot is correctly configured and can receive messages from TrendRadar."
        }
    }

    try:
        response = requests.post(
            webhook_url,
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"}
        )

        print(f"Response Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")

        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 0:
                print("✅ Success: Message sent successfully!")
            else:
                print(f"❌ Failed: Feishu API returned error code {result.get('code')}: {result.get('msg')}")
                sys.exit(1)
        else:
            print("❌ Failed: HTTP request failed.")
            sys.exit(1)

    except Exception as e:
        print(f"❌ Exception: {e}")
        sys.exit(1)

if __name__ == "__main__":
    verify_feishu()
