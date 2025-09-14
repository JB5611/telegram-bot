#!/usr/bin/env python3
import requests
import sys

# Replace with your actual bot token
BOT_TOKEN = "8350047097:AAF5CHxgcFPHHYxlrS57TGbQ75Cr6BfUdMU"

def test_bot_token():
    try:
        # Test the bot token by making a simple API call
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            print("✅ Bot token is valid!")
            print(f"Bot info: {response.json()}")
            return True
        else:
            print(f"❌ Bot token error: HTTP {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Telegram servers. Check your internet connection.")
        return False
    except requests.exceptions.Timeout:
        print("❌ Connection timeout. Check your network or try again later.")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_bot_token()