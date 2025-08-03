import PyPDF2
from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from transformers import DistilBertTokenizer, DistilBertModel
import torch
import re
from typing import Dict
from pydantic import BaseModel
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to specific origins in production
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Mount static files first, then the frontend
app.mount("/static", StaticFiles(directory="build/static"), name="static")
app.mount("/app", StaticFiles(directory="build", html=True), name="frontend")

@app.get("/")
async def root():
    """Redirect root to frontend application."""
    return RedirectResponse(url="/app/")

# Load pre-trained DistilBERT model and tokenizer
tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
model = DistilBertModel.from_pretrained('distilbert-base-uncased')

# Keywords for market relevance
MARKET_KEYWORDS = {
    'high': ['ai', 'machine learning', 'blockchain', 'iot', 'healthcare', 'fintech', 'cybersecurity'],
    'medium': ['web development', 'mobile app', 'cloud computing', 'data analytics'],
    'low': ['basic', 'simple', 'traditional']
}

class ProjectInput(BaseModel):
    title: str
    proposal_text: str

def extract_text_from_pdf(file: UploadFile) -> str:
    """Extract text from a PDF file."""
    try:
        reader = PyPDF2.PdfReader(file.file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        logger.error(f"Error extracting PDF: {str(e)}")
        return f"Error reading PDF: {str(e)}"

def get_text_embedding(text: str) -> torch.Tensor:
    """Generate DistilBERT embedding for text."""
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512, clean_up_tokenization_spaces=True)
    with torch.no_grad():
        outputs = model(**inputs)
    return outputs.last_hidden_state.mean(dim=1).squeeze()

def score_market_performance(title: str, proposal_text: str) -> Dict:
    """Score market performance based on title and proposal."""
    logger.info(f"Processing title: {title[:50]}...")
    combined_text = title + " " + proposal_text
    embedding = get_text_embedding(combined_text)
    score = 50
    for category, keywords in MARKET_KEYWORDS.items():
        for keyword in keywords:
            if re.search(rf'\b{keyword}\b', combined_text.lower()):
                logger.info(f"Found keyword '{keyword}' in category '{category}'")
                if category == 'high':
                    score += 20
                elif category == 'medium':
                    score += 10
                else:
                    score -= 10
    complexity = torch.norm(embedding).item()
    score += min(int(complexity / 10), 20)
    score = max(0, min(100, score))
    category = "High" if score >= 80 else "Medium" if score >= 60 else "Low"
    logger.info(f"Final score: {score}, Category: {category}")
    return {"score": score, "category": category, "details": "Based on keyword analysis and text complexity."}

@app.options("/analyze")
async def options_analyze():
    """Handle CORS preflight requests for /analyze."""
    return JSONResponse(content={})

@app.post("/analyze")
async def analyze_project(title: str = Form(...), proposal: UploadFile = File(...)):
    """API endpoint to analyze FYP title and proposal."""
    logger.info(f"Received POST /analyze with title: {title}, filename: {proposal.filename}")
    try:
        if proposal.filename.endswith(".pdf"):
            proposal_text = extract_text_from_pdf(proposal)
        else:
            proposal_text = (await proposal.read()).decode("utf-8")
        result = score_market_performance(title, proposal_text)
        return JSONResponse(content=result)
    except Exception as e:
        logger.error(f"Error in /analyze: {str(e)}")
        return JSONResponse(content={"error": str(e)}, status_code=400)

@app.post("/analyze_text")
async def analyze_project_text(project: ProjectInput):
    """API endpoint for text-based input."""
    logger.info(f"Received POST /analyze_text with title: {project.title}")
    try:
        result = score_market_performance(project.title, project.proposal_text)
        return JSONResponse(content=result)
    except Exception as e:
        logger.error(f"Error in /analyze_text: {str(e)}")
        return JSONResponse(content={"error": str(e)}, status_code=400)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)