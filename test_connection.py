import requests
import socket
import time

def test_ip_connection():
    """Test connection to your specific IP"""
    ip = "10.0.0.237"
    port = 5000
    
    print(f"🔍 Testing connection to {ip}:{port}")
    print("=" * 40)
    
    # Test 1: Check if port is open
    print(f"[1] Testing if port {port} is open...")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        result = sock.connect_ex((ip, port))
        sock.close()
        
        if result == 0:
            print(f"  ✅ Port {port} is OPEN on {ip}")
        else:
            print(f"  ❌ Port {port} is CLOSED on {ip}")
            print(f"     👉 Your Flask server is not running or not accessible")
            return False
    except Exception as e:
        print(f"  ❌ Socket error: {e}")
        return False
    
    # Test 2: HTTP requests
    test_urls = [
        f"http://{ip}:{port}/test",
        f"http://{ip}:{port}/api/test",
        f"http://localhost:{port}/test"
    ]
    
    print(f"\n[2] Testing HTTP connections...")
    success_count = 0
    
    for url in test_urls:
        print(f"  Testing: {url}")
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"    ✅ SUCCESS - Status: {response.status_code}")
                print(f"    📄 Response: {response.text[:100]}...")
                success_count += 1
            else:
                print(f"    ⚠️  Got response but status: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print(f"    ❌ Connection refused")
        except requests.exceptions.Timeout:
            print(f"    ❌ Timeout (server too slow)")
        except requests.exceptions.ReadTimeout:
            print(f"    ❌ Read timeout (server hung)")
        except Exception as e:
            print(f"    ❌ Error: {e}")
    
    print(f"\n🎯 RESULTS:")
    print("=" * 40)
    if success_count > 0:
        print(f"✅ SUCCESS! {success_count} connections worked")
        print(f"👉 Use this in your React Native app: {ip}:5000")
        print(f"🌐 Test URL: http://{ip}:5000/test")
    else:
        print(f"❌ NO connections worked")
        print(f"\n🔧 TROUBLESHOOTING:")
        print(f"1. Make sure Flask server is running:")
        print(f"   python quick_test.py")
        print(f"2. Check Windows Firewall")
        print(f"3. Try running Flask as administrator")
        print(f"4. Make sure Flask binds to 0.0.0.0, not 127.0.0.1")
    
    return success_count > 0

if __name__ == "__main__":
    test_ip_connection()