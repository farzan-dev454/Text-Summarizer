import streamlit as st
import requests
import os
from dotenv import load_dotenv
import logging
import re
from io import StringIO

# Set up logging
logging.basicConfig(level=logging.INFO)

# Constants
MAX_TEXT_LENGTH = 10000
SUMMARY_MAX_TOKENS = 300
MODEL_NAME = "llama-3.1-8b-instant"  # Confirm with Groq docs

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY not found in environment variables. Please set it in a .env file.")
    st.stop()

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
    
    prompt = f"Please summarize the following text in 3-5 sentences:\n\n{text}"
    
    data = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": SUMMARY_MAX_TOKENS
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()  # Raises an exception for non-2xx status codes
        result = response.json()
        if 'choices' in result and result['choices']:
            return result['choices'][0]['message']['content']
        else:
            logging.error("API response missing 'choices' or is empty.")
            return "Error: Unexpected API response format."
    except requests.exceptions.JSONDecodeError as e:
        logging.error(f"Failed to decode JSON from API response: {e}")
        return f"Error: Invalid JSON response from API - {e}"
    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed: {e}")
        return f"Error: API request failed - {e}"
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return f"Error: {e}"
def highlight_search(text: str, query: str) -> str:
    """Highlight search query in text using Markdown."""
    if not query:
        return text
    # Use regex to find and highlight (case-insensitive)
    highlighted = re.sub(f"({re.escape(query)})", r"**\1**", text, flags=re.IGNORECASE)
    return highlighted

# Streamlit App
st.title("📄 Text Summarizer with Search")
st.markdown("Upload a text file (drag-and-drop like Google Drive), search within it, and get an AI-powered summary using Groq.")

# File uploader (drag-and-drop)
uploaded_file = st.file_uploader("Choose a text file", type=["txt", "md"], help="Drag and drop or browse to select a file.")

if uploaded_file is not None:
    # Read the file
    try:
        text = StringIO(uploaded_file.getvalue().decode("utf-8")).read()
        st.success(f"File '{uploaded_file.name}' loaded! ({len(text)} characters)")
        
        # Truncate if too long
        if len(text) > MAX_TEXT_LENGTH:
            truncated = text[:MAX_TEXT_LENGTH]
            last_space = truncated.rfind(' ')
            if last_space > 0:
                text = truncated[:last_space]
            st.warning(f"Text truncated to {len(text)} characters (nearest word boundary).")
        
        # Search functionality
        st.subheader("🔍 Search in Text")
        search_query = st.text_input("Enter a keyword to search and highlight (optional):", "")
        if search_query:
            highlighted_text = highlight_search(text, search_query)
            st.markdown("**Highlighted Text:**")
            st.markdown(highlighted_text)
            # Option to summarize only matching sections
            matches = re.findall(f".*?{re.escape(search_query)}.*?(?=\n|$)", text, re.IGNORECASE)
            if matches:
                filtered_text = "\n".join(matches)
                st.info(f"Found {len(matches)} matching sections. Summarizing filtered text.")
                text_to_summarize = filtered_text
            else:
                st.warning("No matches found. Summarizing full text.")
                text_to_summarize = text
        else:
            text_to_summarize = text
        
        # Summarize button
        if st.button("🤖 Generate Summary"):
            with st.spinner("Generating summary..."):
                summary = summarize_text(text_to_summarize)
            
            st.subheader("SUMMARY")
            st.write(summary)
            
            # Download option
            summary_content = f"SUMMARY\n{'='*50}\n\n{summary}\n\n{'='*50}\nOriginal file: {uploaded_file.name}\nOriginal length: {len(text)} characters\nModel: {MODEL_NAME}\n"
            st.download_button(
                label="📥 Download Summary",
                data=summary_content,
                file_name=f"{uploaded_file.name}_summary.txt",
                mime="text/plain"
            )
    
    except UnicodeDecodeError:
        st.error("File encoding issue. Please ensure the file is in UTF-8 format.")
    except Exception as e:
        st.error(f"Error loading file: {e}")
else:
    st.info("Please upload a file to get started.")

# Footer
st.markdown("---")
st.markdown("Built with Streamlit and Groq API. For your NLP learning journey!")