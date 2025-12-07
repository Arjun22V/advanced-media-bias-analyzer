"""Quick script to check if the server is running"""
import requests
import sys
import time

def check_server():
    print("Checking if Media Bias Analyzer server is running...")
    print("=" * 50)
    
    url = "http://127.0.0.1:5000"
    
    try:
        # Try health endpoint
        print(f"Checking {url}/health...")
        response = requests.get(f"{url}/health", timeout=2)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Server is RUNNING!")
            print(f"\nStatus: {data.get('status', 'unknown')}")
            print("\nAvailable Features:")
            for feature, available in data.get('features', {}).items():
                status = "✅" if available else "❌"
                print(f"  {status} {feature}")
            
            print(f"\n🌐 Server URL: {url}")
            print("📝 Open media_bias_frontend.html in your browser")
            print("🔍 Or test at: http://127.0.0.1:5000/")
            return True
        else:
            print(f"❌ Server responded with status code: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Server is NOT running")
        print("\nTo start the server, run:")
        print("  py -3 media_bias_analyzer.py")
        print("  or")
        print("  python media_bias_analyzer.py")
        return False
    except Exception as e:
        print(f"❌ Error checking server: {e}")
        return False

if __name__ == "__main__":
    # Give server a moment to start if just started
    time.sleep(1)
    check_server()

