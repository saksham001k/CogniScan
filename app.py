import pytesseract
from PIL import Image, ImageEnhance
from summarizer import summarize_text
from doubt_detector import detect_doubts, explain_term
import os

def extract_text_from_image(image_path):
    """Extract text from an image using Tesseract with preprocessing."""
    try:
        image = Image.open(image_path)
        image = image.convert('L')  # grayscale
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        print(f"Error reading image: {e}")
        return ""

def analyze_notes(image_path):
    print("\n" + "="*50)
    print("AI NOTES ORGANIZER - ANALYSIS")
    print("="*50)
    
    print("\n⏳ Extracting text from image...")
    extracted_text = extract_text_from_image(image_path)
    
    if not extracted_text:
        print("❌ No text found.")
        return
    
    print("\n✅ EXTRACTED TEXT")
    print("-" * 40)
    print(extracted_text[:500] + ("..." if len(extracted_text) > 500 else ""))
    print("-" * 40)
    
    print("\n⏳ Generating summary...")
    summary = summarize_text(extracted_text, num_sentences=3)
    
    print("\n📝 SUMMARY")
    print("-" * 40)
    print(summary)
    print("-" * 40)
    
    print("\n🔍 DOUBT DETECTION")
    print("-" * 40)
    doubts = detect_doubts(extracted_text)
    if doubts:
        print("Potentially confusing terms found:")
        for term in doubts[:5]:  # limit to top 5
            explanation = explain_term(term)
            print(f"\n  • {term.upper()}")
            print(f"    {explanation}")
    else:
        print("No technical terms detected.")
    print("-" * 40)
    
    # Save to file
    with open("analysis_report.txt", "w", encoding="utf-8") as f:
        f.write("EXTRACTED TEXT:\n")
        f.write(extracted_text + "\n\n")
        f.write("SUMMARY:\n")
        f.write(summary + "\n\n")
        f.write("DOUBTFUL TERMS:\n")
        for term in doubts:
            f.write(f"{term}: {explain_term(term)}\n")
    
    print("\n💾 Report saved to 'analysis_report.txt'.")
    print("="*50)

def main():
    print("Welcome to CogniScan - AI Notes Organizer")
    print("\n1. Analyze an image file")
    print("2. Use default test image")
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        image_path = input("Enter image filename: ").strip()
        if not os.path.exists(image_path):
            print("File not found. Using default.")
            image_path = "test_note.png"
    else:
        image_path = "test_note.png"
    
    analyze_notes(image_path)

if __name__ == "__main__":
    main()