#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ThamizhiMorph Test & Example Script
Demonstrates how to use the API programmatically
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:5000"
PARSE_ENDPOINT = f"{BASE_URL}/parse"
HEALTH_ENDPOINT = f"{BASE_URL}/health"

# Sample Tamil texts
SAMPLE_TEXTS = [
    # Simple sentences
    "தமிழ் வாழ்க",
    "நான் படிக்கிறேன்",
    "இது ஒரு புத்தகம்",
    
    # Complex sentences
    "அதிகாரப்பூர்வ விண்ணப்பப் செயல்முறை கொடானுகப்பட்டது",
    "தமிழ்க் கற்றறிதல் மேம்படுத்தப்பட்டுக் கொண்டிருக்கிறது",
    
    # Mixed content
    "நாம் 2024ம் ஆண்டில் நன்னிலை பெற்றுக் கொள்வோம்",
    "Hello வணக்கம், Tamil சொல்.",
]

def check_health():
    """Check if the API is running"""
    print("\n========================================")
    print("Checking API Health...")
    print("========================================")
    
    try:
        response = requests.get(HEALTH_ENDPOINT)
        data = response.json()
        
        print(f"Status: {data.get('status', 'unknown')}")
        print(f"NLP Initialized: {data.get('nlp_initialized', False)}")
        print(f"FSTs Loaded: {data.get('fsts_loaded', False)}")
        print(f"Guessers Loaded: {data.get('gussers_loaded', False)}")
        
        return data.get('status') == 'ok'
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure the Flask app is running!")
        return False

def parse_text(text):
    """Parse Tamil text and get morphological analysis"""
    try:
        response = requests.post(
            PARSE_ENDPOINT,
            json={"text": text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def display_results(text, results):
    """Display analysis results in a formatted way"""
    print("\n" + "="*60)
    print(f"Text: {text}")
    print("="*60)
    
    if not results or not results.get('success'):
        print(f"Error: {results.get('error', 'Unknown error')}")
        return
    
    word_results = results.get('results', [])
    
    # Statistics
    total = len(word_results)
    found = len([w for w in word_results if w.get('type') == 'found'])
    guessed = len([w for w in word_results if w.get('type') == 'guessed'])
    unknown = len([w for w in word_results if w.get('type') == 'unknown'])
    
    print(f"\nTotal Words: {total} | Found: {found} | Guessed: {guessed} | Unknown: {unknown}")
    print("-"*60)
    
    # Display each word
    for idx, word_data in enumerate(word_results, 1):
        word = word_data.get('word', '?')
        pos = word_data.get('pos', '?')
        type_ = word_data.get('type', 'unknown')
        analyses = word_data.get('analyses', [])
        
        print(f"\n[{idx}] {word}")
        print(f"    POS: {pos}")
        print(f"    Type: {type_.upper()}")
        
        if analyses:
            for i, analysis in enumerate(analyses, 1):
                lemma = analysis.get('lemma', '?')
                morph_pos = analysis.get('pos', '?')
                tags = analysis.get('tags', '?')
                
                print(f"    Analysis {i}:")
                print(f"      Lemma: {lemma}")
                print(f"      POS: {morph_pos}")
                print(f"      Tags: {tags}")

def analyze_batch(texts):
    """Analyze multiple texts"""
    print("\n\n" + "="*60)
    print("BATCH ANALYSIS")
    print("="*60)
    
    results_summary = []
    total_time = 0
    
    for text in texts:
        start_time = time.time()
        results = parse_text(text)
        elapsed = time.time() - start_time
        total_time += elapsed
        
        if results and results.get('success'):
            word_count = len(results.get('results', []))
            found_count = len([w for w in results.get('results', []) if w.get('type') == 'found'])
            guessed_count = len([w for w in results.get('results', []) if w.get('type') == 'guessed'])
            
            results_summary.append({
                'text': text[:30] + '...' if len(text) > 30 else text,
                'words': word_count,
                'found': found_count,
                'guessed': guessed_count,
                'time': elapsed
            })
        
        display_results(text, results)
    
    # Print summary
    print("\n\n" + "="*60)
    print("BATCH SUMMARY")
    print("="*60)
    print(f"{'Text':<35} {'Words':<8} {'Found':<8} {'Guessed':<8} {'Time (s)':<10}")
    print("-"*60)
    
    for summary in results_summary:
        print(f"{summary['text']:<35} {summary['words']:<8} {summary['found']:<8} {summary['guessed']:<8} {summary['time']:<10.3f}")
    
    print(f"\nTotal processing time: {total_time:.3f} seconds")
    print(f"Average time per text: {total_time/len(texts):.3f} seconds")

def test_api():
    """Test the API with various scenarios"""
    print("\n" + "="*60)
    print("API TEST SCENARIOS")
    print("="*60)
    
    # Test 1: Empty text
    print("\n[TEST 1] Empty text")
    result = parse_text("")
    if result and result.get('error'):
        print("✓ Correctly rejected empty text")
    else:
        print("✗ Should reject empty text")
    
    # Test 2: Single word
    print("\n[TEST 2] Single word")
    result = parse_text("தமிழ்")
    if result and result.get('success'):
        print(f"✓ Successfully analyzed single word: {result['results'][0]['word']}")
    else:
        print("✗ Failed to analyze single word")
    
    # Test 3: Unknown word
    print("\n[TEST 3] Unknown/Guessed word")
    result = parse_text("tamilXYZ123")
    if result and result.get('success'):
        print(f"✓ Handled unknown word: {result['results']}")
    else:
        print("✗ Failed to handle unknown word")
    
    # Test 4: Mixed Tamil and English
    print("\n[TEST 4] Mixed content")
    result = parse_text("Hello தமிழ் world")
    if result and result.get('success'):
        types = [r.get('type') for r in result['results']]
        print(f"✓ Detected word types: {types}")
    else:
        print("✗ Failed to process mixed content")
    
    # Test 5: Punctuation
    print("\n[TEST 5] With punctuation")
    result = parse_text("நன்றி, நண்பா!")
    if result and result.get('success'):
        print(f"✓ Handled punctuation: {len(result['results'])} elements parsed")
    else:
        print("✗ Failed to handle punctuation")

def interactive_mode():
    """Interactive mode for analyzing custom text"""
    print("\n" + "="*60)
    print("INTERACTIVE MODE")
    print("="*60)
    print("Enter Tamil text to analyze (type 'quit' to exit)")
    print("="*60)
    
    while True:
        try:
            text = input("\nEnter text: ").strip()
            
            if text.lower() == 'quit':
                print("Exiting...")
                break
            
            if not text:
                print("Please enter some text")
                continue
            
            print("Processing...")
            results = parse_text(text)
            display_results(text, results)
        
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")

def main():
    """Main function"""
    print("\n")
    print("╔════════════════════════════════════════╗")
    print("║  ThamizhiMorph API Test Suite          ║")
    print("║  Version 1.0                           ║")
    print("╚════════════════════════════════════════╝")
    
    # Check if API is available
    if not check_health():
        print("\n⚠️ API is not available!")
        print("Please start the Flask application first:")
        print("  python app.py")
        return
    
    print("\n✓ API is running and healthy")
    
    # Show menu
    while True:
        print("\n" + "="*60)
        print("MENU")
        print("="*60)
        print("1. Test API with sample texts")
        print("2. Run API tests")
        print("3. Analyze custom text (interactive)")
        print("4. Exit")
        print("="*60)
        
        choice = input("Select option (1-4): ").strip()
        
        if choice == '1':
            analyze_batch(SAMPLE_TEXTS)
        elif choice == '2':
            test_api()
        elif choice == '3':
            interactive_mode()
        elif choice == '4':
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == '__main__':
    main()
