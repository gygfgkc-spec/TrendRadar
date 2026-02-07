import os
import requests
import json
import sys

def verify_feishu():
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")
    if not webhook_url:
        print("❌ FEISHU_WEBHOOK_URL environment variable is not set.")
        return False

    print(f"Testing Feishu Webhook: {webhook_url}")

    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ TrendRadar Feishu Webhook Verification: Connection Successful!"
        }
    }

    try:
        response = requests.post(
            webhook_url,
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"},
            timeout=10
        )

        print(f"Response Status Code: {response.status_code}")
        print(f"Response Content: {response.text}")

        if response.status_code == 200:
            try:
                result = response.json()
                if result.get("code") == 0: # Feishu success code
                     print("✅ Feishu notification sent successfully.")
                     return True
                else:
                     print(f"❌ Feishu API returned error: {result}")
                     return False
            except json.JSONDecodeError:
                print(f"❌ Failed to parse response JSON: {response.text}")
                return False
        else:
            print(f"❌ HTTP Request failed with status code {response.status_code}")
            return False

    except Exception as e:
        print(f"❌ Error sending request: {e}")
        return False

if __name__ == "__main__":
    if verify_feishu():
        sys.exit(0)
    else:
        sys.exit(1)
