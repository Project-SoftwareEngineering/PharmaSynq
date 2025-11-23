import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv('GEMINI_API_KEY')

if not api_key or api_key == 'your-gemini-api-key-here':
    print("❌ Error: GEMINI_API_KEY not configured in .env file")
    exit(1)

print(f"✓ API Key loaded: {api_key[:20]}...")

try:
    # Configure Gemini - using your working format
    genai.configure(api_key=api_key)
    print("✓ Gemini configured successfully")
    
    # Test with gemini-2.5-flash model using your exact working config
    generation_config = {"temperature": 0.9, "top_p": 1, "top_k": 1, "max_output_tokens": 2048}
    model = genai.GenerativeModel("gemini-2.5-flash", generation_config=generation_config)
    print("✓ Model initialized: gemini-2.5-flash")
    
    # Send a simple test request
    print("\nSending test request...")
    response = model.generate_content('Say hello in one word')
    
    print("\n" + "="*50)
    print("✓ SUCCESS! Gemini API is working perfectly!")
    print("="*50)
    print(f"Response: {response.text}")
    print("\n✓ Your system is ready to use Gemini AI for OCR!")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    print("\nPossible issues:")
    print("1. API key might be invalid")
    print("2. Network connection problem")
    print("3. API quota exceeded")
    print("4. Model not available")
