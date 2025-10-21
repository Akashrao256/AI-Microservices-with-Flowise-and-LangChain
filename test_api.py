"""
Test script for AI Microservices API
Run this after starting the server to verify all endpoints work correctly
"""

import requests
import json
from time import sleep

BASE_URL = "http://localhost:8000"

def print_section(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_health_check():
    print_section("Testing Health Check")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
    return response.status_code == 200

def test_summarization():
    print_section("Testing Text Summarization")
    
    text = """
    Artificial intelligence (AI) is intelligence demonstrated by machines, 
    in contrast to the natural intelligence displayed by humans and animals. 
    Leading AI textbooks define the field as the study of intelligent agents: 
    any device that perceives its environment and takes actions that maximize 
    its chance of successfully achieving its goals. Colloquially, the term 
    artificial intelligence is often used to describe machines that mimic 
    cognitive functions that humans associate with the human mind, such as 
    learning and problem solving.
    """
    
    response = requests.post(
        f"{BASE_URL}/api/summarize",
        json={
            "text": text,
            "summary_type": "concise"
        }
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"\nOriginal Length: {data['original_length']}")
        print(f"Summary Length: {data['summary_length']}")
        print(f"Compression Ratio: {data['compression_ratio']}")
        print(f"\nSummary:\n{data['summary']}")
        return True
    else:
        print(f"Error: {response.text}")
        return False

def test_document_qa():
    print_section("Testing Document Q&A")
    
    # Add a document
    print("\n1. Adding document...")
    doc_text = """
    Python is a high-level, interpreted programming language. 
    It was created by Guido van Rossum and first released in 1991. 
    Python's design philosophy emphasizes code readability with its 
    notable use of significant whitespace. Python is dynamically typed 
    and garbage-collected. It supports multiple programming paradigms, 
    including structured, object-oriented, and functional programming.
    """
    
    response = requests.post(
        f"{BASE_URL}/api/documents/add",
        json={
            "text": doc_text,
            "collection_name": "test_collection",
            "metadata": {"source": "Python Intro"}
        }
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.text}")
        return False
    
    # Wait a moment for indexing
    sleep(1)
    
    # Query the document
    print("\n2. Querying document...")
    response = requests.post(
        f"{BASE_URL}/api/documents/query",
        json={
            "question": "Who created Python?",
            "collection_name": "test_collection",
            "k": 2
        }
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"\nQuestion: {data['question']}")
        print(f"Answer: {data['answer']}")
        print(f"\nNumber of sources: {len(data['sources'])}")
        return True
    else:
        print(f"Error: {response.text}")
        return False

def test_learning_path():
    print_section("Testing Learning Path Generation")
    
    response = requests.post(
        f"{BASE_URL}/api/learning-path/generate",
        json={
            "topic": "Python Programming",
            "skill_level": "beginner",
            "duration_weeks": 4,
            "goals": [
                "Learn Python basics",
                "Build a simple project"
            ]
        }
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"\nTopic: {data.get('metadata', {}).get('topic', 'N/A')}")
        print(f"Duration: {data.get('metadata', {}).get('duration_weeks', 'N/A')} weeks")
        
        if 'overview' in data:
            print(f"\nOverview:\n{data['overview'][:200]}...")
        
        return True
    else:
        print(f"Error: {response.text}")
        return False

def test_quiz_generation():
    print_section("Testing Quiz Generation")
    
    response = requests.post(
        f"{BASE_URL}/api/learning-path/quiz",
        json={
            "topic": "Python Basics",
            "difficulty": "easy",
            "num_questions": 3
        }
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"\nTopic: {data['topic']}")
        print(f"Difficulty: {data['difficulty']}")
        print(f"\nQuiz Preview:\n{data['quiz'][:300]}...")
        return True
    else:
        print(f"Error: {response.text}")
        return False

def main():
    print("\n" + "="*60)
    print("  AI Microservices API - Test Suite")
    print("="*60)
    print("\nMake sure the server is running on http://localhost:8000")
    print("Press Enter to start testing...")
    input()
    
    results = {
        "Health Check": False,
        "Summarization": False,
        "Document Q&A": False,
        "Learning Path": False,
        "Quiz Generation": False
    }
    
    try:
        results["Health Check"] = test_health_check()
        sleep(1)
        
        results["Summarization"] = test_summarization()
        sleep(2)
        
        results["Document Q&A"] = test_document_qa()
        sleep(2)
        
        results["Learning Path"] = test_learning_path()
        sleep(2)
        
        results["Quiz Generation"] = test_quiz_generation()
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to the server!")
        print("Make sure the server is running on http://localhost:8000")
        return
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        return
    
    # Print summary
    print_section("Test Results Summary")
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name:.<40} {status}")
        if not passed:
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("  ✓ All tests passed!")
    else:
        print("  ✗ Some tests failed. Check the output above.")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
