import pytesseract
from PIL import Image
from summarizer import summarize_text
from doubt_detector import detect_doubts, explain_term

def extract_text_from_image(image_path):
    """Extract text from an image using Tesseract with preprocessing."""
    try:
        image = Image.open(image_path)
        # Preprocess: convert to grayscale
        image = image.convert('L')
        # Increase contrast (optional)
        from PIL import ImageEnhance
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)
        
        # Save preprocessed image for debugging
        image.save("preprocessed.png")
        
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        print(f"Error reading image: {e}")
        return ""

def main():
    image_path = input("Enter the path of your notes image (or press Enter to use test_note.png): ").strip()
    if not image_path:
        image_path = "test_note.png"
    
    print("\n⏳ Extracting text from image...")
    extracted_text = extract_text_from_image(image_path)
    
    if not extracted_text:
        print("No text found. Please check the image.")
        return
    
    print("\n✅ Extracted Text:")
    print("-" * 40)
    print(extracted_text)
    print("-" * 40)
    
    print("\n⏳ Generating summary...")
    summary = summarize_text(extracted_text, num_sentences=2)
    
    print("\n📝 Summary:")
    print("-" * 40)
    print(summary)
    print("-" * 40)
    
    print("\n🔍 Checking for confusing terms...")
    doubts = detect_doubts(extracted_text)
    if doubts:
        print("Potentially confusing terms found:")
        for term in doubts:
            explanation = explain_term(term)
            print(f"  • {term}: {explanation}")
    else:
        print("No confusing terms detected.")

if __name__ == "__main__":
    main()