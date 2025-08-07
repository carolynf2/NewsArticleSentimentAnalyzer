#!/usr/bin/env python3
"""
Sentiment Analyzer - Classify article sentiment using TextBlob
"""

from textblob import TextBlob
import sys
import os

def analyze_sentiment(text):
    """
    Analyze the sentiment of the given text using TextBlob.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        dict: Dictionary containing polarity, subjectivity, and sentiment classification
    """
    blob = TextBlob(text)
    
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    # Classify sentiment based on polarity
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    return {
        'polarity': polarity,
        'subjectivity': subjectivity,
        'sentiment': sentiment
    }

def analyze_file(file_path):
    """
    Analyze sentiment of text from a .txt file.
    
    Args:
        file_path (str): Path to the .txt file
        
    Returns:
        dict: Dictionary containing analysis results or error information
    """
    try:
        if not os.path.exists(file_path):
            return {'error': f"File '{file_path}' not found."}
        
        if not file_path.lower().endswith('.txt'):
            return {'error': "Please provide a .txt file."}
        
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read().strip()
        
        if not content:
            return {'error': "File is empty."}
        
        result = analyze_sentiment(content)
        result['file_path'] = file_path
        result['word_count'] = len(content.split())
        result['char_count'] = len(content)
        
        return result
        
    except Exception as e:
        return {'error': f"Error reading file: {str(e)}"}

def main():
    """Main function to run the sentiment analyzer."""
    print("=== Sentiment Analyzer ===")
    print("Choose an option:")
    print("1. Analyze text input")
    print("2. Analyze news article (.txt file)")
    print("3. Quit")
    print()
    
    while True:
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            analyze_text_mode()
        elif choice == '2':
            analyze_file_mode()
        elif choice in ['3', 'quit', 'exit', 'q']:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")

def analyze_text_mode():
    """Interactive mode for analyzing text input."""
    print("\n=== Text Analysis Mode ===")
    print("Enter text to analyze (or 'back' to return to main menu):\n")
    
    while True:
        text = input("Text: ").strip()
        
        if text.lower() in ['back', 'b']:
            print()
            return
        
        if not text:
            print("Please enter some text to analyze.\n")
            continue
        
        result = analyze_sentiment(text)
        
        print(f"\nSentiment Analysis Results:")
        print(f"Text: '{text}'")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Polarity: {result['polarity']:.3f} (range: -1 to 1)")
        print(f"Subjectivity: {result['subjectivity']:.3f} (range: 0 to 1)")
        print("-" * 50)
        
        print("Score Explanation:")
        print("• Polarity: -1 (negative) to 1 (positive)")
        print("• Subjectivity: 0 (objective) to 1 (subjective)")
        print()

def analyze_file_mode():
    """Interactive mode for analyzing .txt files."""
    print("\n=== File Analysis Mode ===")
    print("Enter path to .txt file (or 'back' to return to main menu):\n")
    
    while True:
        file_path = input("File path: ").strip()
        
        if file_path.lower() in ['back', 'b']:
            print()
            return
        
        if not file_path:
            print("Please enter a file path.\n")
            continue
        
        result = analyze_file(file_path)
        
        if 'error' in result:
            print(f"Error: {result['error']}\n")
            continue
        
        print(f"\n=== File Analysis Results ===")
        print(f"File: {result['file_path']}")
        print(f"Word Count: {result['word_count']}")
        print(f"Character Count: {result['char_count']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Polarity: {result['polarity']:.3f} (range: -1 to 1)")
        print(f"Subjectivity: {result['subjectivity']:.3f} (range: 0 to 1)")
        print("-" * 60)
        
        print("Score Explanation:")
        print("• Polarity: -1 (negative) to 1 (positive)")
        print("• Subjectivity: 0 (objective) to 1 (subjective)")
        print()

if __name__ == "__main__":
    main()