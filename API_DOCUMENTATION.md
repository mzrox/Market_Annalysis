# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
This API does not require authentication.

## Endpoints

### 1. Root Redirect
**GET** `/`

Redirects to the frontend application.

**Response:**
- **302 Redirect** to `/app/`

---

### 2. Analyze Project (File Upload)
**POST** `/analyze`

Analyzes a project title and uploaded proposal file to determine market potential.

**Parameters:**
- `title` (form-data, required): The project title as a string
- `proposal` (form-data, required): The proposal file (PDF or TXT)

**Request Example:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "title=AI-Powered Healthcare System" \
  -F "proposal=@proposal.pdf"
```

**Response:**
```json
{
  "score": 85,
  "category": "High",
  "details": "Based on keyword analysis and text complexity."
}
```

**Status Codes:**
- `200 OK`: Analysis completed successfully
- `400 Bad Request`: Invalid input or file processing error

---

### 3. Analyze Project (Text Input)
**POST** `/analyze_text`

Analyzes a project using direct text input instead of file upload.

**Request Body:**
```json
{
  "title": "AI-Powered Healthcare System",
  "proposal_text": "This project aims to develop an artificial intelligence system for healthcare diagnosis using machine learning algorithms..."
}
```

**Response:**
```json
{
  "score": 85,
  "category": "High", 
  "details": "Based on keyword analysis and text complexity."
}
```

**Status Codes:**
- `200 OK`: Analysis completed successfully
- `400 Bad Request`: Invalid input data

---

### 4. CORS Preflight
**OPTIONS** `/analyze`

Handles CORS preflight requests for the analyze endpoint.

**Response:**
```json
{}
```

**Status Codes:**
- `200 OK`: CORS preflight successful

---

## Data Models

### ProjectInput
```json
{
  "title": "string (required)",
  "proposal_text": "string (required)"
}
```

### AnalysisResult
```json
{
  "score": "integer (0-100)",
  "category": "string (High|Medium|Low)",
  "details": "string"
}
```

### ErrorResponse
```json
{
  "error": "string"
}
```

## Scoring Algorithm

The analysis algorithm evaluates projects based on:

### 1. Keyword Analysis
Projects are scored based on the presence of market-relevant keywords:

**High Value Keywords (+20 points each):**
- ai, machine learning, blockchain, iot, healthcare, fintech, cybersecurity

**Medium Value Keywords (+10 points each):**
- web development, mobile app, cloud computing, data analytics

**Low Value Keywords (-10 points each):**
- basic, simple, traditional

### 2. Text Complexity
- Uses DistilBERT embeddings to analyze text complexity
- Higher complexity generally indicates more sophisticated projects
- Contributes up to 20 additional points to the score

### 3. Scoring Scale
- **Final Score Range:** 0-100 points
- **High Market Potential:** 80-100 points
- **Medium Market Potential:** 60-79 points  
- **Low Market Potential:** 0-59 points

## File Support

### Supported Formats
- **PDF Files (.pdf):** Text is extracted using PyPDF2
- **Text Files (.txt):** Direct text processing

### File Size Limits
- No explicit limits set (depends on server configuration)
- Large files may cause longer processing times

### Text Extraction
- PDF text extraction quality depends on the source file
- Scanned PDFs without OCR may not extract text properly
- Text encoding is handled automatically

## Error Handling

### Common Error Scenarios

**File Processing Errors:**
```json
{
  "error": "Error reading PDF: [specific error message]"
}
```

**Missing Parameters:**
```json
{
  "error": "Field required"
}
```

**Server Errors:**
```json
{
  "error": "Internal server error: [specific error message]"
}
```

## Rate Limiting
Currently, no rate limiting is implemented. In production environments, consider implementing rate limiting to prevent abuse.

## CORS Configuration
The API allows requests from all origins (`*`) for development. In production, restrict to specific domains:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)
```

## Example Usage

### Python Example
```python
import requests

# Analyze with file upload
files = {'proposal': open('proposal.pdf', 'rb')}
data = {'title': 'AI Healthcare System'}
response = requests.post('http://localhost:8000/analyze', files=files, data=data)
result = response.json()
print(f"Score: {result['score']}, Category: {result['category']}")

# Analyze with text input
payload = {
    "title": "AI Healthcare System",
    "proposal_text": "This project develops AI for medical diagnosis..."
}
response = requests.post('http://localhost:8000/analyze_text', json=payload)
result = response.json()
print(f"Score: {result['score']}, Category: {result['category']}")
```

### JavaScript Example
```javascript
// Analyze with file upload
const formData = new FormData();
formData.append('title', 'AI Healthcare System');
formData.append('proposal', fileInput.files[0]);

fetch('/analyze', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => {
  console.log(`Score: ${data.score}, Category: ${data.category}`);
});

// Analyze with text input
fetch('/analyze_text', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    title: 'AI Healthcare System',
    proposal_text: 'This project develops AI for medical diagnosis...'
  })
})
.then(response => response.json())
.then(data => {
  console.log(`Score: ${data.score}, Category: ${data.category}`);
});
```

## Deployment Notes

### Production Considerations
1. **Environment Variables:** Set appropriate host and port configurations
2. **CORS Origins:** Restrict to specific domains
3. **File Size Limits:** Implement appropriate limits for file uploads
4. **Rate Limiting:** Add rate limiting middleware
5. **Logging:** Configure appropriate logging levels
6. **Error Handling:** Implement comprehensive error responses
7. **Security:** Add input validation and sanitization

### Health Check
The API doesn't currently include a dedicated health check endpoint. Consider adding:

```python
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}
```
