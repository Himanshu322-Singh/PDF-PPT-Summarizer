import os
import io
from flask import Flask, request, render_template
import fitz  # PyMuPDF
from pptx import Presentation
import openai

app = Flask(__name__)

openai.api_key = os.getenv("OPENAI_API_KEY", "")


def extract_text_from_pdf(file_stream):
    doc = fitz.open(stream=file_stream, filetype="pdf")
    text = []
    for page in doc:
        text.append(page.get_text())
    return "\n".join(text)


def extract_text_from_pptx(file_stream):
    pres = Presentation(io.BytesIO(file_stream))
    text = []
    for slide in pres.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text.append(shape.text)
    return "\n".join(text)


def summarize_text(text):
    if not text.strip():
        return "No text found to summarize."

    prompt = (
        "Summarize the following text in a simple short paragraph. "
        "Keep it concise and mention only the key points.\n\n" + text
    )

    if not openai.api_key:
        return "OPENAI_API_KEY not found. Set it in your environment."

    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=250,
            temperature=0.5,
            top_p=1,
        )
        return response.choices[0].text.strip()
    except Exception as e:
        return f"Error from OpenAI: {e}"


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/summarize", methods=["POST"])
def summarize():
    if "document" not in request.files:
        return render_template("index.html", error="No file uploaded.")

    file = request.files["document"]
    if file.filename == "":
        return render_template("index.html", error="No file selected.")

    content = file.read()
    file_ext = file.filename.lower().split(".")[-1]

    if file_ext == "pdf":
        text = extract_text_from_pdf(content)
    elif file_ext in ["pptx", "ppt"]:
        try:
            text = extract_text_from_pptx(content)
        except Exception:
            return render_template("index.html", error="Unable to parse PPT file.")
    else:
        return render_template("index.html", error="Unsupported format. Upload PDF or PPTX.")

    summary = summarize_text(text)
    return render_template("index.html", summary=summary, raw_text=text[:5000])


if __name__ == "__main__":
    app.run(debug=True, port=5000)
