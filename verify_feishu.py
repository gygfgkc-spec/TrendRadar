#!/usr/bin/env python3
# coding=utf-8
"""
TrendRadar Feishu Webhook Verification Tool
"""

import os
import sys
import json
import requests
import time

def main():
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("   TrendRadar Feishu Webhook Verification Tool")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # 1. Get Webhook URL
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL")

    if not webhook_url:
        print("\n⚠️  No FEISHU_WEBHOOK_URL found in environment variables.")
        print("Please paste your Feishu Webhook URL below:")
        try:
            webhook_url = input("> ").strip()
        except EOFError:
            pass

    if not webhook_url:
        print("\n❌ Error: No Webhook URL provided. Exiting.")
        sys.exit(1)

    print(f"\nTesting URL: {webhook_url[:10]}...{webhook_url[-5:]}")

    # 2. Construct Payload
    # Using the exact structure found in trendradar/notification/senders.py
    payload = {
        "msg_type": "text",
        "content": {
            "text": "✅ TrendRadar Connection Verified!\n\nThis message confirms that your Feishu bot is published and the Webhook URL is correct.\n\nTrendRadar 连通性测试通过！\n此消息确认您的飞书机器人已发布且 Webhook 地址正确。"
        }
    }

    headers = {
        "Content-Type": "application/json"
    }

    # 3. Send Request
    print("Sending test message...")
    try:
        response = requests.post(webhook_url, headers=headers, json=payload, timeout=10)

        print(f"Response Code: {response.status_code}")
        print(f"Response Body: {response.text}")

        if response.status_code == 200:
            result = response.json()
            if result.get("StatusCode") == 0 or result.get("code") == 0:
                print("\n✅ SUCCESS! The message has been sent to your Feishu group.")
                print("If you see the message in Feishu, you are all set!")
            else:
                print("\n❌ FAILED: The server returned an error.")
                print(f"Error Message: {result.get('msg') or result.get('StatusMessage')}")
                print("Tip: Check if the bot is 'Published' in the Feishu Developer Console.")
        else:
            print(f"\n❌ FAILED: HTTP {response.status_code}")

    except Exception as e:
        print(f"\n❌ ERROR: Connection failed. {e}")
        print("Tip: Check your network connection and the URL validity.")

if __name__ == "__main__":
    main()
