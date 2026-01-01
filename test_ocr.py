import pytesseract
from PIL import Image
import os

# Optional: Uncomment below line if tesseract still not in PATH sometimes
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Create a simple image with text for testing (we'll draw using PIL)
# Step 1: Create an image with some handwritten-style text (simulated)
image = Image.new('RGB', (400, 150), color='white')

# We'll draw text on it (simulating a note)
from PIL import ImageDraw, ImageFont

draw = ImageDraw.Draw(image)
# Try to use a default font (handwritten style if available)
try:
    font = ImageFont.truetype("arial.ttf", 24)
except:
    font = ImageFont.load_default()

draw.text((20, 50), "Hello, this is a test note.", fill='black', font=font)
draw.text((20, 90), "AI Notes Organizer project.", fill='black', font=font)

# Save the image
image.save("test_note.png")
print("Test image saved as test_note.png")

# Step 2: Extract text using Tesseract
extracted_text = pytesseract.image_to_string(Image.open("test_note.png"))
print("\n--- Extracted Text ---")
print(extracted_text)