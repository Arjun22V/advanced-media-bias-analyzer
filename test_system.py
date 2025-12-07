"""
Test script for Media Bias Analyzer
Tests the system with sample articles
"""
import requests
import json
import os

def test_health_check():
    """Test the health endpoint."""
    print("=" * 50)
    print("Testing Health Check Endpoint...")
    print("=" * 50)
    try:
        response = requests.get('http://127.0.0.1:5000/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Health check passed!")
            print(f"Status: {data.get('status')}")
            print("\nAvailable Features:")
            for feature, available in data.get('features', {}).items():
                status = "✅" if available else "❌"
                print(f"  {status} {feature}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Is it running on http://127.0.0.1:5000?")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_analyze_with_files():
    """Test analysis with file uploads."""
    print("\n" + "=" * 50)
    print("Testing Analysis with File Uploads...")
    print("=" * 50)
    
    # Check if test files exist
    test_files = ['test_article1.txt', 'test_article2.txt']
    existing_files = [f for f in test_files if os.path.exists(f)]
    
    if not existing_files:
        print("⚠️  No test files found. Creating test files...")
        create_test_files()
        existing_files = test_files
    
    try:
        files = []
        for filename in existing_files:
            if os.path.exists(filename):
                files.append(('files', (filename, open(filename, 'rb'), 'text/plain')))
        
        if not files:
            print("❌ No files to upload")
            return False
        
        print(f"Uploading {len(files)} file(s)...")
        response = requests.post(
            'http://127.0.0.1:5000/analyze',
            files=files,
            timeout=30
        )
        
        # Close file handles
        for _, file_tuple in files:
            file_tuple[1].close()
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Analysis successful!")
            print(f"\nSummary: {data.get('summary', 'N/A')}")
            print(f"\nNumber of articles analyzed: {len(data.get('articles', []))}")
            
            for i, article in enumerate(data.get('articles', []), 1):
                print(f"\n--- Article {i} ---")
                print(f"Source: {article.get('source', 'N/A')}")
                print(f"Title: {article.get('title', 'N/A')}")
                print(f"Bias Score: {article.get('bias_score', 0):.2f}")
                print(f"Confidence: {article.get('confidence', 0):.2f}")
                print(f"Tone: {article.get('tone', 'N/A')}")
                print(f"Biased Sentences: {len(article.get('biased_sentences', []))}")
            
            print(f"\nMost Biased: {data.get('most_biased_source', 'N/A')}")
            print(f"Least Biased: {data.get('least_biased_source', 'N/A')}")
            
            # Save full response
            with open('test_output.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print("\n✅ Full response saved to test_output.json")
            return True
        else:
            print(f"❌ Analysis failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Is it running?")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_analyze_with_json():
    """Test analysis with JSON input."""
    print("\n" + "=" * 50)
    print("Testing Analysis with JSON Input...")
    print("=" * 50)
    
    test_data = {
        "articles": [
            {
                "text": "The government announced a new policy today. The policy was developed after consultation with experts.",
                "source": "Neutral News",
                "filename": "neutral.txt"
            },
            {
                "text": "The government today unveiled a shocking new policy that will destroy the lives of millions. This disgraceful move is clearly corrupt and designed to betray public trust.",
                "source": "Biased News",
                "filename": "biased.txt"
            }
        ]
    }
    
    try:
        response = requests.post(
            'http://127.0.0.1:5000/analyze',
            json=test_data,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ JSON analysis successful!")
            print(f"Summary: {data.get('summary', 'N/A')[:200]}...")
            return True
        else:
            print(f"❌ JSON analysis failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def create_test_files():
    """Create test article files."""
    with open('test_article1.txt', 'w', encoding='utf-8') as f:
        f.write("""Breaking News: Government Announces New Policy

The government today announced a new policy that will affect millions of citizens. The policy was developed after extensive consultation with stakeholders and experts in the field. According to officials, the changes are designed to improve efficiency and reduce costs while maintaining quality of service.

Several groups have expressed interest in the new policy, with some welcoming the changes as necessary modernization. The implementation is expected to begin next quarter after final regulatory approval.

The policy includes provisions for public input and regular review cycles to ensure it meets its intended goals.""")
    
    with open('test_article2.txt', 'w', encoding='utf-8') as f:
        f.write("""Shocking Government Policy Sparks Outrage

The government today unveiled a disgraceful new policy that will dramatically impact millions of citizens. Critics are calling it a shocking betrayal of public trust, with many labeling the move as clearly corrupt and designed only to benefit special interests.

This outrageous policy was obviously rushed through without proper consultation, ignoring the concerns of ordinary citizens. The decision has sparked widespread outrage and condemnation from advocacy groups who say this is clearly an attack on working families.

Experts warn that this policy could have catastrophic consequences, calling it an unprecedented disaster. Many are demanding immediate reversal of what they call a scandalous betrayal of democratic principles.""")

def main():
    """Run all tests."""
    print("\n" + "=" * 50)
    print("MEDIA BIAS ANALYZER - SYSTEM TEST")
    print("=" * 50)
    print("\nMake sure the server is running on http://127.0.0.1:5000")
    print("Start it with: python media_bias_analyzer.py\n")
    
    results = []
    
    # Test 1: Health check
    results.append(("Health Check", test_health_check()))
    
    # Test 2: File upload analysis
    results.append(("File Upload Analysis", test_analyze_with_files()))
    
    # Test 3: JSON analysis
    results.append(("JSON Analysis", test_analyze_with_json()))
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    total_passed = sum(1 for _, passed in results if passed)
    print(f"\nTotal: {total_passed}/{len(results)} tests passed")

if __name__ == '__main__':
    main()

