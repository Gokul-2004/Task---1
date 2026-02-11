# PDF Summary Tool

A FastAPI-based web application that extracts text from PDF files and generates intelligent summaries using LSA (Latent Semantic Analysis).

## Features

- 📄 PDF text extraction using pdfplumber
- 🤖 Smart summarization using sumy LSA algorithm
- 📊 Statistics (word count, character count, sentences)
- 🎨 Clean, modern web interface
- 🐳 Docker support

## Project Structure

```
.
├── tool.py                 # FastAPI backend
├── index.html             # Frontend (HTML/CSS/JS)
├── requirements_tool.txt  # Python dependencies
├── Dockerfile             # Docker configuration
└── docker-compose.yml     # Docker Compose configuration
```

## Quick Start

### Option 1: Using Docker (Recommended)

```bash
# Build and run with docker-compose
docker-compose up -d

# Or build and run manually
docker build -t pdf-summary .
docker run -p 8000:8000 pdf-summary
```

Access the app at: http://localhost:8000

### Option 2: Local Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements_tool.txt

# Run the application
python3 tool.py
```

Access the app at: http://localhost:8000

## Usage

1. Open http://localhost:8000 in your browser
2. Click the upload area to select a PDF file
3. Click "Generate Summary"
4. View the AI-generated summary and statistics

## API Endpoint

**POST** `/summarize-pdf/`

- **Parameters:**
  - `file`: PDF file (required)
  - `max_sentences`: Number of sentences in summary (default: 5)

- **Response:**
```json
{
  "filename": "document.pdf",
  "status": "success",
  "data": {
    "summary": "...",
    "word_count": 1234,
    "character_count": 7890,
    "total_sentences": 45
  }
}
```

## Technologies

- **Backend:** FastAPI, pdfplumber, sumy, nltk
- **Frontend:** HTML, CSS, JavaScript
- **Summarization:** LSA (Latent Semantic Analysis)

## Docker Commands

```bash
# Build image
docker build -t pdf-summary .

# Run container
docker run -d -p 8000:8000 --name pdf-summary pdf-summary

# Stop container
docker stop pdf-summary

# View logs
docker logs pdf-summary

# Remove container
docker rm pdf-summary
```

## License

MIT
