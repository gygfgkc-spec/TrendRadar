import os
import sys
import json
import requests
import argparse

def verify_feishu(webhook_url):
    """
    Verify Feishu Webhook status.
    """
    if not webhook_url:
        print("❌ Error: Webhook URL is empty.")
        return False

    print(f"🔍 Testing Feishu Webhook: {webhook_url[:10]}******")

    headers = {"Content-Type": "application/json"}
    payload = {
        "msg_type": "text",
        "content": {
            "text": "Feishu Webhook Connection Test: Success\n\nThis message confirms that your Feishu Robot is correctly configured and PUBLISHED."
        }
    }

    try:
        response = requests.post(webhook_url, headers=headers, json=payload, timeout=10)

        print(f"Response Status Code: {response.status_code}")
        try:
            result = response.json()
            print(f"Response Body: {json.dumps(result, indent=2, ensure_ascii=False)}")

            # Check Feishu specific error codes
            code = result.get("code") or result.get("StatusCode")
            msg = result.get("msg") or result.get("StatusMessage")

            if code == 0:
                print("✅ Success! The robot is working correctly.")
                return True
            elif code == 19001:
                print("❌ Error 19001: Param invalid.")
                print("👉 Common Cause: The robot is NOT PUBLISHED.")
                print("👉 Solution: Go to Feishu Open Platform -> Robot Management -> Version Management and click 'Publish'.")
            else:
                print(f"❌ Error {code}: {msg}")
                return False

        except json.JSONDecodeError:
            print(f"Response Body (Raw): {response.text}")
            return False

    except Exception as e:
        print(f"❌ Connection Failed: {e}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify Feishu Webhook")
    parser.add_argument("url", nargs="?", help="Feishu Webhook URL")
    args = parser.parse_args()

    url = args.url or os.environ.get("FEISHU_WEBHOOK_URL")

    if not url:
        print("Usage: python scripts/verify_feishu.py <webhook_url>")
        print("   or: export FEISHU_WEBHOOK_URL=... && python scripts/verify_feishu.py")
        sys.exit(1)

    verify_feishu(url)
