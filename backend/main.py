from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from dotenv import load_dotenv
import os

from google import genai
from pypdf import PdfReader
from io import BytesIO

# Load environment variables
load_dotenv()

# Create Gemini client
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class NotesRequest(BaseModel):
    notes: str


@app.post("/summarize")
def summarize(data: NotesRequest):

    prompt = (
        "Summarize the following notes in simple language.\n\n"
        f"Notes:\n{data.notes}"
    )


    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "summary": response.text
    }

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    pdf_bytes = await file.read()

    reader = PdfReader(BytesIO(pdf_bytes))

    text = ""

    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    text = text[:30000]
    prompt = f"""
You are an expert AI study assistant.

Convert the following lecture notes into structured exam preparation notes.

Follow this exact format:

TITLE:
Write a suitable title for the topic.

SUMMARY:
Write a concise overview of the complete document.

MAIN CONCEPTS:

For each important concept:

CONCEPT NAME:

Definition:
Explain in 2-3 simple sentences.

Key Points:
- Important point 1
- Important point 2
- Important point 3

Exam Focus:
Write what a student should remember for exams.

KEY TERMS:
Term - Meaning


OUTPUT RULES:
- Use plain text only.
- Do not use markdown formatting.
- Do not use asterisks (*).
- Do not use bold text.
- Do not use # symbols.
- Use simple hyphen (-) bullets for lists.
- Use numbered lists where required.
- Keep headings exactly as written above.
- Use clear spacing between sections.
- Use simple English.
- Do not add information that is not present in the notes.
- Cover important concepts from the entire document.
- Focus on definitions, algorithms, formulas, processes, and comparisons.

Lecture Notes:

{text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "summary": response.text
    }