# AI Text Summarizer

Fast AI-powered text summarization with both command-line and web interfaces. Built with Groq's Llama 3.1 API.

## Features

**Command-Line:**
- 📄 Summarize any .txt file in seconds
- 💾 Auto-save summaries with metadata
- 🔒 Smart text truncation at word boundaries

**Web Interface:**
- 🎯 Drag-and-drop file upload
- 🔍 Search & highlight keywords
- ✂️ Summarize only matching sections
- 📥 One-click download

## Quick Start
```bash
# Install dependencies
pip install requests python-dotenv streamlit

# Create .env file
echo "GROQ_API_KEY=your_key_here" > .env

# Run command-line version
python text_summarizer.py

# OR run web version
streamlit run streamlit_summarizer.py
```

## Usage

### Command-Line
```bash
$ python text_summarizer.py
Enter filename: article.txt
✅ File loaded! (5432 characters)
🤖 Generating summary...

==================================================
SUMMARY: [Your AI summary appears here]
==================================================

Save summary? (yes/no): yes
✅ Saved to: article_summary.txt
```

### Web Interface
1. Run `streamlit run streamlit_summarizer.py`
2. Upload .txt or .md file
3. Optional: Search for keywords to summarize only matching sections
4. Click "Generate Summary"
5. Download result

## Configuration

Edit constants at top of file:
```python
MAX_TEXT_LENGTH = 10000       # Max characters
SUMMARY_MAX_TOKENS = 300      # Summary length
MODEL_NAME = "llama-3.1-8b-instant"  # AI model
```

Change summary style:
```python
"temperature": 0.3  # 0.2 = factual, 0.7 = creative
```

## File Structure
```
text-summarizer/
├── text_summarizer.py          # Command-line version
├── streamlit_summarizer.py     # Web version
├── .env                        # API key (create this)
├── .gitignore
└── README.md
```

## Requirements

- Python 3.8+
- Groq API key ([free signup](https://console.groq.com))

## Troubleshooting

**"API key not found"**
- Check `.env` file has: `GROQ_API_KEY=gsk_...` (no quotes, no spaces)

**"File encoding issue"**
- Save file as UTF-8 in your text editor

**"Text truncated"**
- Normal for files >10,000 chars. Increase `MAX_TEXT_LENGTH` if needed.

## Tech Stack

- **Groq API** - LLM inference
- **Streamlit** - Web UI
- **Python Requests** - HTTP calls
- **python-dotenv** - Environment variables

## Use Cases

- 📊 Condense long reports
- 📧 Summarize email threads  
- 📚 Academic paper summaries
- 🔍 Extract key info from documents

## Future Enhancements

- [ ] PDF support
- [ ] Batch processing
- [ ] Multiple summary lengths
- [ ] Bullet point summaries

## License

Free for personal use and learning.

## Contact

**GitHub:** [@farzan-dev454](https://github.com/farzan-dev454)  
**Email:** farzan7856@gmail.com

---

Built with ❤️ for NLP learning journey • February 2026