import requests
import json
from datetime import datetime

# Base URL for the backend API
BASE_URL = "http://127.0.0.1:5000"

def test_health_check():
    """Test the health check endpoint"""
    print("1. Testing Health Check Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
        else:
            print(f"❌ Health check failed with status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {e}")
    print("-" * 50)

def test_get_all_papers():
    """Test fetching all papers"""
    print("\n2. Testing Get All Papers...")
    try:
        response = requests.get(f"{BASE_URL}/api/papers")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Successfully fetched papers")
            print(f"   - Success: {data['success']}")
            print(f"   - Number of papers: {data['count']}")
            print(f"   - Cached: {data.get('cached', False)}")
            
            # Display first paper as example
            if data['papers']:
                first_paper = data['papers'][0]
                print(f"\n   First paper example:")
                print(f"   - Title: {first_paper['title'][:80]}...")
                print(f"   - Field: {first_paper['field']}")
                print(f"   - Source: {first_paper['source']}")
                print(f"   - Date: {first_paper['date']}")
                print(f"   - Authors: {', '.join(first_paper['authors'][:2])}")
        else:
            print(f"❌ Failed with status code: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print("-" * 50)

def test_get_papers_by_field(field):
    """Test fetching papers for a specific field"""
    print(f"\n3. Testing Get Papers for field: {field}...")
    try:
        response = requests.get(f"{BASE_URL}/api/papers?field={field}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Successfully fetched {field} papers")
            print(f"   - Number of papers: {data['count']}")
            
            # Check if all papers are from the requested field
            if field != 'all' and data['papers']:
                field_matches = sum(1 for p in data['papers'] if p['field'] == field)
                print(f"   - Papers matching field '{field}': {field_matches}/{len(data['papers'])}")
        else:
            print(f"❌ Failed with status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print("-" * 50)

def test_clear_cache():
    """Test clearing the cache"""
    print("\n4. Testing Clear Cache Endpoint...")
    try:
        response = requests.post(f"{BASE_URL}/api/clear-cache")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Cache cleared successfully: {data}")
        else:
            print(f"❌ Failed with status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print("-" * 50)

def test_all_fields():
    """Test fetching papers for all available fields"""
    fields = ['all', 'physics', 'mathematics', 'computer_science', 
              'biology', 'medicine', 'economics', 'philosophy', 'history']
    
    print("\n5. Testing All Fields...")
    for field in fields:
        try:
            response = requests.get(f"{BASE_URL}/api/papers?field={field}")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {field}: {data['count']} papers")
            else:
                print(f"❌ {field}: Failed with status {response.status_code}")
        except Exception as e:
            print(f"❌ {field}: Error - {e}")
    print("-" * 50)

def display_paper_details(papers, max_papers=3):
    """Display detailed information about papers"""
    print(f"\n6. Detailed Paper Information (showing {min(len(papers), max_papers)} papers)...")
    for i, paper in enumerate(papers[:max_papers]):
        print(f"\nPaper {i+1}:")
        print(f"  Title: {paper['title']}")
        print(f"  Field: {paper['field']}")
        print(f"  Source: {paper['source']}")
        print(f"  Date: {paper['date']}")
        print(f"  Authors: {', '.join(paper['authors'])}")
        print(f"  URL: {paper['url']}")
        print(f"  Abstract: {paper['abstract'][:200]}...")
    print("-" * 50)

def main():
    """Run all tests"""
    print("=" * 50)
    print("Science Feed Backend API Test Suite")
    print(f"Testing API at: {BASE_URL}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    # Make sure the backend is running
    print("\n⚠️  Make sure the backend is running (python app.py)")
    input("Press Enter to start testing...")
    
    # Run tests
    test_health_check()
    test_get_all_papers()
    test_get_papers_by_field('physics')
    test_clear_cache()
    test_all_fields()
    
    # Get papers and display details
    try:
        response = requests.get(f"{BASE_URL}/api/papers")
        if response.status_code == 200:
            data = response.json()
            if data['papers']:
                display_paper_details(data['papers'])
    except:
        pass
    
    print("\n✅ Testing complete!")

if __name__ == "__main__":
    main()