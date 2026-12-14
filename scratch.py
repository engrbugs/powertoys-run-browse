#!/usr/bin/env python3
"""Test Hermes Agent API connection."""

import json
import urllib.request
import urllib.error

# Hermes Agent configuration
SERVER_URL = "http://192.168.1.89:8642"
# Update this key to match your ~/.hermes/.env API_SERVER_KEY value
# Common defaults: "change-me-local-dev" or leave as None if no auth
SERVER_AUTH_KEY = "2E4SqUa7nsUwSPWODlo0ndn9LNNhcdnawNDH0agEAZo7d2jybdE7yzf7AgVbQR3s"

def test_hermes_agent():
    """Test a simple grammar correction with Hermes Agent."""
    
    # Test text
    test_text = "hello world first two hour Hermes agent"
    
    # Build the request
    endpoint = "/v1/chat/completions"
    payload = {
        "model": "hermes-agent",
        "messages": [
            {
                "role": "system",
                "content": "You are a concise grammar corrector. Fix grammar, spelling, and punctuation only. Return only the corrected text."
            },
            {
                "role": "user",
                "content": test_text
            }
        ],
        "stream": False
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    if SERVER_AUTH_KEY:
        headers["Authorization"] = f"Bearer {SERVER_AUTH_KEY}"
        print(f"Using auth key: {SERVER_AUTH_KEY[:10]}...")
    else:
        print("No auth key configured")
    
    try:
        print(f"Testing connection to: {SERVER_URL}{endpoint}")
        print(f"Input text: {test_text}")
        print("-" * 60)
        
        request = urllib.request.Request(
            f"{SERVER_URL.rstrip('/')}{endpoint}",
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            
            # Extract the corrected text
            if "choices" in result and result["choices"]:
                corrected = result["choices"][0]["message"]["content"]
                print(f"✓ Connection successful!")
                print(f"Corrected text: {corrected}")
                return corrected
            else:
                print("Unexpected response format:")
                print(json.dumps(result, indent=2))
                
    except urllib.error.URLError as e:
        print(f"✗ Connection failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure Hermes Agent is running: hermes gateway")
        print("2. Check the server is listening on http://127.0.0.1:8642")
        print("3. Verify your API key matches in ~/.hermes/.env")
        return None
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

if __name__ == "__main__":
    test_hermes_agent()
