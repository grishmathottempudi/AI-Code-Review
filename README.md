# 💻 AI Code Review (Gemini)

An AI-powered Code Review application built using **Python**, **Gradio**, and the **Google Gemini API**. The application analyzes source code, identifies bugs, suggests performance improvements, reviews coding style, detects potential security issues, and generates an improved version of the code in the selected programming language.

---

## Features

- 💻 Review source code using AI
- 🐞 Detect bugs and logical errors
- ⚡ Suggest performance improvements
- 📝 Recommend better coding style
- 🔒 Identify security issues
- 🔄 Generate improved code
- ⭐ Provide an overall rating out of 10
- 🌐 Interactive Gradio web interface

---

## Technologies Used

- Python
- Gradio
- Google Gemini API (`google-genai`)

---

## Project Structure

```
AI-Code-Review/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Code-Review.git

cd AI-Code-Review
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API Key

Replace:

```python
client = genai.Client(api_key="YOUR_GEMINI_API_KEY")
```

with your own Gemini API key.

Or use an environment variable:

```python
import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
```

---

## Run the Application

```bash
python app.py
```

Gradio will launch a local server, typically at:

```
http://127.0.0.1:7860
```

Open the URL in your browser.

---

## How to Use

1. Paste your source code into the text box.
2. Select the input programming language.
3. Select the output programming language.
4. Click **Submit**.
5. View the AI-generated code review.

---

## Review Includes

- 📄 Summary
- 🐞 Bug Detection
- ⚡ Performance Improvements
- 📝 Code Style Suggestions
- 🔒 Security Analysis
- 🔄 Improved Code
- ⭐ Overall Rating

---

## Supported Languages

- Python
- Java
- HTML
- CSS

---

## Example Workflow

```
Paste Source Code
        │
        ▼
Select Input Language
        │
        ▼
Select Output Language
        │
        ▼
Google Gemini API
        │
        ▼
AI Code Review
        │
        ▼
Display Results
```

---

## Future Improvements

- Support more programming languages
- Syntax highlighting
- Download review as PDF
- Copy improved code
- Complexity analysis
- Code explanation mode
- AI-powered debugging
- GitHub repository integration

---

## Author

**Grishma Thottempudi**

B.Tech – Data Science

---

## License

This project is developed for educational and learning purposes.
