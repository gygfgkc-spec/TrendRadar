# coding=utf-8
import os
import requests
import json
import sys

def verify_feishu():
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")
    if not webhook_url:
        print("❌ FEISHU_WEBHOOK_URL environment variable is not set.")
        # We exit with 1 if the env var is missing in a real run,
        # but for syntax checking purposes in the sandbox, this is fine.
        sys.exit(1)

    print(f"Testing Feishu Webhook...")

    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ TrendRadar Feishu Webhook Verification Successful!"
        }
    }

    try:
        response = requests.post(
            webhook_url,
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        response.raise_for_status()
        result = response.json()

        # Feishu returns code 0 on success
        if result.get("code") == 0:
            print("✅ Verification successful! Message sent.")
        else:
            print(f"❌ Verification failed. Feishu API returned error: {result}")
            sys.exit(1)

    except Exception as e:
        print(f"❌ Verification failed. Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    verify_feishu()
