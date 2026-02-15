import requests
import os
from dotenv import load_dotenv
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)

# Constants
MAX_TEXT_LENGTH = 10000
SUMMARY_MAX_TOKENS = 300
MODEL_NAME = "llama-3.1-8b-instant"  # Confirm this with Groq docs

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

def summarize_text(text: str) -> str:
    """Send text to Groq API and return a summary.
    
    Args:
        text (str): The text to summarize.
    
    Returns:
        str: The summarized text or an error message.
    """
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Improved prompt
    prompt = f"Please summarize the following text in 3-5 sentences:\n\n{text}"
    
    data = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": SUMMARY_MAX_TOKENS
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        result = response.json()
        if 'choices' in result and result['choices']:
            return result['choices'][0]['message']['content']
        else:
            return "Error: Unexpected API response format."
    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed: {e}")
        return f"Error: API request failed - {e}"
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return f"Error: {e}"

# Main program
print("📄 Text Summarizer")
print("="*50)

filename = input("\nEnter the filename to summarize (e.g., article.txt): ")

try:
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"File '{filename}' not found.")
    
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    
    if len(text) > MAX_TEXT_LENGTH:
        # Truncate at word boundary
        truncated = text[:MAX_TEXT_LENGTH]
        last_space = truncated.rfind(' ')
        if last_space > 0:
            text = truncated[:last_space]
        else:
            text = truncated
        print(f"Text truncated to {len(text)} characters (nearest word boundary).")
    
    print(f"\n✅ File loaded! ({len(text)} characters)")
    print("\n🤖 Generating summary...\n")
    
    summary = summarize_text(text)
    
    print("="*50)
    print("SUMMARY:")
    print("="*50)
    print(summary)
    print("="*50)
    
    save = input("\nSave summary to file? (yes/no): ")
    if save.lower() in ["yes", "y"]:
        # Better filename handling
        base, ext = os.path.splitext(filename)
        summary_filename = f"{base}_summary.txt"
        
        with open(summary_filename, "w", encoding="utf-8") as file:
            file.write("SUMMARY\n")
            file.write("="*50 + "\n\n")
            file.write(summary)
            file.write("\n\n" + "="*50 + "\n")
            file.write(f"Original file: {filename}\n")
            file.write(f"Original length: {len(text)} characters\n")
            file.write(f"Model: {MODEL_NAME}\n")
        
        print(f"✅ Summary saved to: {summary_filename}")

except FileNotFoundError as e:
    print(f"❌ Error: {e}")
    print("Make sure the file exists and is accessible.")
except UnicodeDecodeError:
    print("❌ Error: File encoding issue. Try saving the file as UTF-8.")
except Exception as e:
    print(f"❌ Unexpected error: {e}")