import os
import sys
import json
import requests

def main():
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")
    if not webhook_url:
        print("❌ Error: FEISHU_WEBHOOK_URL environment variable is not set.")
        # If in a CI environment (GITHUB_ACTIONS=true), exit with error.
        # But for local testing without env var, just warn.
        if os.environ.get("GITHUB_ACTIONS") == "true":
            sys.exit(1)
        else:
            print("⚠️ Skipping verification locally due to missing env var.")
            sys.exit(0)

    payload = {
        "msg_type": "text",
        "content": {
            "text": "TrendRadar Feishu Webhook Verification: Success!"
        }
    }

    try:
        response = requests.post(
            webhook_url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        response.raise_for_status()

        # Check if Feishu returns success in JSON body
        # Feishu often returns 200 even on error, check 'code' or 'StatusCode'
        try:
            resp_json = response.json()
            if resp_json.get("code") == 0 or resp_json.get("StatusCode") == 0:
                print("✅ Verification successful!")
                print(f"Response: {resp_json}")
                sys.exit(0)
            else:
                print(f"❌ Verification failed (API error): {resp_json}")
                sys.exit(1)
        except json.JSONDecodeError:
             print(f"✅ Verification successful (Status 200) but invalid JSON response.")
             sys.exit(0)

    except requests.exceptions.RequestException as e:
        print(f"❌ Verification failed (Request error): {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
