#!/usr/bin/env python3
import os
import sys
import json
import requests

def main():
    # 1. Get Webhook URL
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")

    if not webhook_url:
        if len(sys.argv) > 1:
            webhook_url = sys.argv[1]

    if not webhook_url:
        print("Error: Feishu Webhook URL is missing.")
        print("Usage:")
        print("  1. Set environment variable: export FEISHU_WEBHOOK_URL='your_url'")
        print("  2. Pass as argument: python verify_feishu.py 'your_url'")
        sys.exit(1)

    print(f"Testing Feishu Webhook: {webhook_url}")

    # 2. Construct Payload
    payload = {
        "msg_type": "text",
        "content": {
            "text": "TrendRadar Verify: Feishu Webhook is working! ✅"
        }
    }

    # 3. Send Request
    try:
        response = requests.post(
            webhook_url,
            headers={"Content-Type": "application/json"},
            data=json.dumps(payload),
            timeout=10
        )

        print(f"Response Code: {response.status_code}")
        print(f"Response Body: {response.text}")

        if response.status_code == 200:
            # Feishu returns 200 even for some logical errors, check body usually
            data = response.json()
            if data.get("code") == 0:
                print("\n✅ Success! The bot is correctly configured.")
            else:
                print(f"\n❌ Failed! Feishu Error Code: {data.get('code')}, Msg: {data.get('msg')}")
                print("Make sure you have clicked 'Publish' (发布) in the Feishu Bot Builder.")
        else:
            print("\n❌ Failed! HTTP Request failed.")

    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
