import requests
import time
import json

def test_parallel_backend():
    """Test the parallel API backend"""
    ip = "10.0.0.237"
    port = 5000
    base_url = f"http://{ip}:{port}"
    
    print("🧪 TESTING PARALLEL API BACKEND")
    print("=" * 50)
    print(f"Testing server at {ip}:{port}")
    print()
    
    # Test 1: Basic connectivity
    print("[1] Testing basic connectivity...")
    try:
        start = time.time()
        response = requests.get(f"{base_url}/test", timeout=10)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            print(f"  ✅ SUCCESS - {elapsed:.2f}s")
            print(f"     Message: {data.get('message')}")
            print(f"     Server IP: {data.get('server_ip')}")
        else:
            print(f"  ❌ FAILED - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"  ❌ FAILED - Error: {e}")
        return False
    
    # Test 2: API test endpoint
    print("\n[2] Testing API endpoint...")
    try:
        start = time.time()
        response = requests.get(f"{base_url}/api/test", timeout=10)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            print(f"  ✅ SUCCESS - {elapsed:.2f}s")
            print(f"     Features: {', '.join(data.get('features', []))}")
        else:
            print(f"  ❌ FAILED - Status: {response.status_code}")
    except Exception as e:
        print(f"  ❌ FAILED - Error: {e}")
    
    # Test 3: Papers endpoint - ALL FIELDS
    print("\n[3] Testing papers endpoint (all fields)...")
    try:
        start = time.time()
        response = requests.get(f"{base_url}/api/papers?field=all", timeout=20)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            papers = data.get('papers', [])
            sources = data.get('sources', {})
            
            print(f"  ✅ SUCCESS - {elapsed:.2f}s")
            print(f"     Papers count: {len(papers)}")
            print(f"     API response time: {data.get('response_time', 'unknown')}")
            print(f"     Cached: {data.get('cached', False)}")
            print(f"     Sources: {sources}")
            
            if papers:
                print(f"     Sample papers:")
                for i, paper in enumerate(papers[:3]):
                    print(f"       {i+1}. {paper.get('title', 'No title')[:60]}...")
                    print(f"          Source: {paper.get('source')}, Date: {paper.get('date')}")
            
            # Verify we got papers from multiple sources
            if len(sources) >= 2:
                print(f"  🎯 EXCELLENT: Got papers from {len(sources)} different APIs!")
            elif len(sources) == 1:
                print(f"  ⚠️  OK: Got papers from 1 API, others may have failed")
            else:
                print(f"  ❌ PROBLEM: No papers returned")
                
        else:
            print(f"  ❌ FAILED - Status: {response.status_code}")
            print(f"     Response: {response.text[:200]}...")
    except Exception as e:
        print(f"  ❌ FAILED - Error: {e}")
    
    # Test 4: Specific fields
    print("\n[4] Testing specific fields...")
    test_fields = ['physics', 'computer_science', 'medicine', 'biology']
    
    for field in test_fields:
        try:
            start = time.time()
            response = requests.get(f"{base_url}/api/papers?field={field}", timeout=15)
            elapsed = time.time() - start
            
            if response.status_code == 200:
                data = response.json()
                count = len(data.get('papers', []))
                sources = len(data.get('sources', {}))
                cached = data.get('cached', False)
                
                cache_indicator = "📋" if cached else "🌐"
                print(f"     {field:15} {cache_indicator} ✅ {count} papers, {sources} sources ({elapsed:.2f}s)")
            else:
                print(f"     {field:15} ❌ Status {response.status_code}")
        except Exception as e:
            print(f"     {field:15} ❌ Error: {str(e)[:50]}...")
    
    # Test 5: Performance test (cached vs non-cached)
    print("\n[5] Performance test...")
    
    # Clear cache first
    try:
        requests.post(f"{base_url}/api/clear-cache", timeout=5)
        print("     Cache cleared")
    except:
        pass
    
    # First request (should be slow - real API calls)
    try:
        start = time.time()
        response = requests.get(f"{base_url}/api/papers?field=physics", timeout=20)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            cached = data.get('cached', False)
            print(f"     First request:  {elapsed:.2f}s (cached: {cached})")
        else:
            print(f"     First request:  FAILED ({response.status_code})")
    except Exception as e:
        print(f"     First request:  ERROR - {e}")
    
    # Second request (should be fast - cached)
    try:
        start = time.time()
        response = requests.get(f"{base_url}/api/papers?field=physics", timeout=10)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            cached = data.get('cached', False)
            print(f"     Second request: {elapsed:.2f}s (cached: {cached})")
            
            if cached and elapsed < 1.0:
                print(f"     🚀 EXCELLENT: Cache is working perfectly!")
        else:
            print(f"     Second request: FAILED ({response.status_code})")
    except Exception as e:
        print(f"     Second request: ERROR - {e}")
    
    # Test 6: Stress test
    print("\n[6] Quick stress test (5 rapid requests)...")
    for i in range(5):
        try:
            start = time.time()
            response = requests.get(f"{base_url}/api/papers?field=all", timeout=15)
            elapsed = time.time() - start
            
            if response.status_code == 200:
                data = response.json()
                count = len(data.get('papers', []))
                print(f"     Request {i+1}: ✅ {count} papers ({elapsed:.2f}s)")
            else:
                print(f"     Request {i+1}: ❌ Status {response.status_code}")
        except Exception as e:
            print(f"     Request {i+1}: ❌ Error: {str(e)[:50]}...")
        
        time.sleep(0.2)
    
    print("\n🎯 FINAL RESULTS:")
    print("=" * 50)
    print("✅ If most tests passed, your parallel backend is working!")
    print("📱 Your React Native app should now get real papers from multiple APIs")
    print("⚡ Response times should be 10-15s for first request, <1s for cached")
    print("🌍 You should see papers from arXiv, PubMed, Crossref, Semantic Scholar, OpenAlex")
    print(f"🔗 Use this IP in React Native: {ip}:5000")

if __name__ == "__main__":
    test_parallel_backend()