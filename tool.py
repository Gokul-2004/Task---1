from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, FileResponse
import pdfplumber
from typing import Dict
import io
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words
import nltk

app = FastAPI(title="PDF Summary API")

try:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
except:
    pass


def extract_text_from_pdf(pdf_file: bytes) -> str:
    text = ""
    try:
        with pdfplumber.open(io.BytesIO(pdf_file)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading PDF: {str(e)}")
    return text.strip()


def generate_summary(text: str, max_sentences: int = 5) -> Dict[str, any]:
    if not text:
        return {"summary": "No text found in PDF", "word_count": 0, "character_count": 0, "sentences": 0}

    word_count = len(text.split())
    character_count = len(text)
    sentences = [s.strip() for s in text.replace('\n', ' ').split('.') if s.strip()]
    total_sentences = len(sentences)

    try:
        parser = PlaintextParser.from_string(text, Tokenizer("english"))
        stemmer = Stemmer("english")
        summarizer = LsaSummarizer(stemmer)
        summarizer.stop_words = get_stop_words("english")
        summary_sentences_obj = summarizer(parser.document, max_sentences)
        summary = ' '.join([str(sentence) for sentence in summary_sentences_obj])
    except Exception as e:
        print(f"Sumy failed: {e}")
        summary_sentences_list = sentences[:max_sentences]
        summary = '. '.join(summary_sentences_list)
        if summary and not summary.endswith('.'):
            summary += '.'

    return {
        "summary": summary,
        "word_count": word_count,
        "character_count": character_count,
        "total_sentences": total_sentences
    }


@app.get("/")
async def root():
    return FileResponse("index.html")


@app.post("/summarize-pdf/")
async def summarize_pdf(file: UploadFile = File(...), max_sentences: int = 5) -> JSONResponse:
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are accepted")

    try:
        pdf_content = await file.read()
        extracted_text = extract_text_from_pdf(pdf_content)

        if not extracted_text:
            raise HTTPException(status_code=400, detail="No text could be extracted from PDF")

        result = generate_summary(extracted_text, max_sentences)

        return JSONResponse(content={
            "filename": file.filename,
            "status": "success",
            "data": result
        })

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
