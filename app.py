# AI Code Review
!pip install -q gradio google-genai

import google.generativeai as genai
import gradio as gr

# Configure Gemini API
genai.configure(api_key="YOUR_GEMINI_API_KEY")

def review_code(code, input_programming_language, output_programming_language):

    prompt = f"""
Review this code from {input_programming_language} to {output_programming_language}.

Provide:
1. Summary
2. Bugs
3. Performance Improvements
4. Code Style
5. Security Issues
6. Improved Code
7. Rating out of 10

Code:
{code}

Input Programming Language:
{input_programming_language}

Output Programming Language:
{output_programming_language}
"""

    response = genai.GenerativeModel("gemini-2.5-flash").generate_content(
        prompt
    )

    return response.text


demo = gr.Interface(
    fn=review_code,
    inputs=[
        gr.Textbox(label="Code"),
        gr.Dropdown(
            ["python", "java", "html", "css"],
            label="Input Programming Language"
        ),
        gr.Dropdown(
            ["python", "java", "html", "css"],
            label="Output Programming Language"
        ),
    ],
    outputs="markdown",
    title="AI Code Review (Gemini)"
)

demo.launch()
