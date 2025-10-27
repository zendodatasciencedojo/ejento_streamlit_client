#!/usr/bin/env python3
"""
Ejento Passwordless Authentication Script
==========================================
This script helps you retrieve your ejento_access_token using passwordless authentication.

Requirements:
- Python 3.6+
- requests library (install with: pip install requests)

Usage:
    python3 get_token.py
"""

import requests
import json
import sys


def request_authentication_code(base_url, email):
    """
    Step 1: Request authentication code to be sent to email
    
    Args:
        base_url: Your Ejento API base URL
        email: Your email address
        
    Returns:
        bool: True if successful, False otherwise
    """
    print("\n[Step 1] Requesting authentication code...")
    url = f"{base_url}/amigo/api/v2/login/passwordless/request-token"
    
    payload = {"email": email}
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        
        print("✅ Authentication code sent to your email!")
        print(f"   Check your inbox at: {email}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error requesting code: {e}")
        return False


def exchange_code_for_token(base_url, code):
    """
    Step 2: Exchange the email code for access token
    
    Args:
        base_url: Your Ejento API base URL
        code: The code received via email
        
    Returns:
        str: The ejento_access_token, or None if failed
    """
    print("\n[Step 2] Exchanging code for access token...")
    url = f"{base_url}/amigo/api/v2/login/passwordless/exchange-tokens"
    
    payload = {"code": code}
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract token from response
        if "data" in data and "ejento_access_token" in data["data"]:
            token = data["data"]["ejento_access_token"]
            print("✅ Successfully retrieved access token!")
            return token
        else:
            print("❌ Unexpected response format")
            print(f"   Response: {json.dumps(data, indent=2)}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error exchanging code: {e}")
        return None
    except json.JSONDecodeError:
        print("❌ Invalid JSON response from server")
        return None


def main():
    """Main function to run the authentication flow"""
    print("=" * 60)
    print("  Ejento Passwordless Authentication")
    print("=" * 60)
    
    # Get base URL
    print("\n📍 Enter your Ejento API base URL")
    print("   Example: https://your-api.azure-api.net")
    base_url = input("   Base URL: ").strip().rstrip('/')
    
    if not base_url:
        print("❌ Base URL is required!")
        sys.exit(1)
    
    # Get email
    print("\n📧 Enter your email address")
    email = input("   Email: ").strip()
    
    if not email or '@' not in email:
        print("❌ Valid email address is required!")
        sys.exit(1)
    
    # Step 1: Request code
    if not request_authentication_code(base_url, email):
        sys.exit(1)
    
    # Get code from user
    print("\n" + "=" * 60)
    print("🔑 Check your email and enter the authentication code")
    code = input("   Code: ").strip()
    
    if not code:
        print("❌ Code is required!")
        sys.exit(1)
    
    # Step 2: Exchange code for token
    token = exchange_code_for_token(base_url, code)
    
    if token:
        print("\n" + "=" * 60)
        print("✅ SUCCESS! Your ejento_access_token:")
        print("=" * 60)
        print(f"\n{token}\n")
        print("=" * 60)
        print("\n💡 Copy this token and use it in your Streamlit secrets as:")
        print("   ACCESS_TOKEN = \"<your_token>\"")
        print("=" * 60)
    else:
        print("\n❌ Failed to retrieve access token")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

