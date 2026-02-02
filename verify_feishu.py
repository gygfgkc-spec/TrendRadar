import sys
import os
import requests
import json

def verify_feishu_webhook(webhook_url=None):
    """
    Verifies the Feishu Webhook connection by sending a test message.
    """
    if not webhook_url:
        webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")

    if not webhook_url:
        print("Please provide a Feishu Webhook URL.")
        print("Usage: python verify_feishu.py [WEBHOOK_URL]")
        print("Or set FEISHU_WEBHOOK_URL environment variable.")
        try:
            # For interactive local use
            webhook_url = input("Enter Feishu Webhook URL: ").strip()
        except EOFError:
            print("Error: No input provided and no environment variable set.")
            return

    if not webhook_url:
        print("No URL provided. Exiting.")
        return

    # Masking URL for security in logs
    masked_url = webhook_url[:15] + "..." + webhook_url[-5:] if len(webhook_url) > 20 else "..."
    print(f"Testing Webhook: {masked_url}")

    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ TrendRadar Beauty Verification: Your Feishu Robot is connected successfully!"
        }
    }

    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()

        if result.get("code") == 0:
            print("✅ Success! Message sent.")
            print(f"Response: {json.dumps(result, ensure_ascii=False)}")
        else:
            print("❌ Failed. Feishu API returned error.")
            print(f"Response: {json.dumps(result, ensure_ascii=False)}")
            if result.get("code") == 19001:
                print("Tip: This error usually means the param is invalid.")
            if result.get("code") == 9499:
                 print("Tip: Check if the bot is enabled/published in Feishu console.")

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else None
    verify_feishu_webhook(url)
