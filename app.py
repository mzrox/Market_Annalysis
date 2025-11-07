import PyPDF2
from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from transformers import DistilBertTokenizer, DistilBertModel
import torch
import re
from typing import Dict, List
from pydantic import BaseModel
from pathlib import Path
import logging
from collections import Counter
from datetime import datetime, timezone

from dateutil import parser as dateparser
from duckduckgo_search import DDGS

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

STOPWORDS = {
    'the', 'and', 'for', 'with', 'that', 'from', 'this', 'using', 'your', 'project', 'analysis', 'system',
    'will', 'into', 'into', 'into', 'their', 'them', 'have', 'been', 'development', 'application', 'based',
    'design', 'solutions', 'technology', 'approach', 'students', 'final', 'year', 'proposed', 'proposal',
    'market', 'potential', 'study', 'research', 'platform', 'data', 'information', 'management', 'service'
}


def extract_candidate_keywords(text: str, limit: int = 5) -> List[str]:
    """Extract frequent keywords from text for market lookup."""
    words = re.findall(r"[a-zA-Z][a-zA-Z\-]{3,}", text.lower())
    filtered = [word for word in words if word not in STOPWORDS]
    if not filtered:
        return []
    counts = Counter(filtered)
    return [word for word, _ in counts.most_common(limit)]


def get_market_trend_score(keywords: List[str]) -> Dict:
    """Estimate market interest by querying recent news articles for keywords."""
    if not keywords:
        return {"score_bonus": 0, "keywords": [], "notes": "No keywords available for market lookup."}

    ddgs = DDGS()
    now = datetime.now(timezone.utc)
    insights = []
    bonus = 0

    for keyword in keywords:
        try:
            results = list(ddgs.news(keyword, max_results=5))
        except Exception as exc:
            logger.warning(f"Market lookup failed for keyword '{keyword}': {exc}")
            results = []

        result_count = len(results)
        recency_score = 0
        for result in results:
            published_raw = result.get("date")
            if not published_raw:
                continue
            try:
                published = dateparser.parse(published_raw)
                if published.tzinfo is None:
                    published = published.replace(tzinfo=timezone.utc)
                days_old = max((now - published).days, 0)
                recency_score += max(0, 14 - days_old)  # fresher news -> higher score
            except Exception:
                continue

        keyword_bonus = min(result_count * 4 + int(recency_score / 3), 20)
        bonus += keyword_bonus
        insights.append({
            "keyword": keyword,
            "articles_found": result_count,
            "recency_score": recency_score,
            "keyword_bonus": keyword_bonus
        })

    bonus = min(bonus, 30)
    return {
        "score_bonus": bonus,
        "keywords": insights,
        "notes": "Market interest derived from DuckDuckGo news search results."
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
    matched_keywords: List[str] = []
    for category, keywords in MARKET_KEYWORDS.items():
        for keyword in keywords:
            if re.search(rf'\b{keyword}\b', combined_text.lower()):
                logger.info(f"Found keyword '{keyword}' in category '{category}'")
                matched_keywords.append(keyword)
                if category == 'high':
                    score += 20
                elif category == 'medium':
                    score += 10
                else:
                    score -= 10
    complexity = torch.norm(embedding).item()
    score += min(int(complexity / 10), 20)

    candidate_keywords = matched_keywords or extract_candidate_keywords(combined_text)
    market_insights = get_market_trend_score(candidate_keywords)
    score += market_insights["score_bonus"]

    score = max(0, min(100, score))
    category = "High" if score >= 80 else "Medium" if score >= 60 else "Low"
    logger.info(f"Final score: {score}, Category: {category}")
    return {
        "score": score,
        "category": category,
        "details": "Combined keyword analysis, text complexity, and external market interest signals.",
        "market_insights": market_insights
    }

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
    import os
    import uvicorn

    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8001"))
    uvicorn.run(app, host=host, port=port)