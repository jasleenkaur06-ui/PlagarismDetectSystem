import gradio as gr
from utils import calculate_similarity

def check_plagiarism(file1, file2):

    # Read uploaded files
    with open(file1, "r", encoding="utf-8") as f:
        text1 = f.read()

    with open(file2, "r", encoding="utf-8") as f:
        text2 = f.read()

    # Calculate similarity
    score = calculate_similarity(text1, text2)

    # Determine plagiarism level
    if score >= 80:
        status = "🔴 High Plagiarism"
    elif score >= 50:
        status = "🟡 Medium Plagiarism"
    else:
        status = "🟢 Low Plagiarism"

    return f"""
Similarity Score: {score}%

Status: {status}
"""

demo = gr.Interface(
    fn=check_plagiarism,
    inputs=[
        gr.File(label="First Text File", file_types=[".txt"], type="filepath"),
        gr.File(label="Second Text File", file_types=[".txt"], type="filepath")
    ],
    outputs=gr.Textbox(label="Result"),
    title="📄 Plagiarism Detection System",
    description="Upload two text files to compare their similarity."
)

demo.launch()