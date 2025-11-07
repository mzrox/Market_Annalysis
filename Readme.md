# 📊 FYP Market Analysis Tool

An AI-powered web application that analyzes Final Year Project (FYP) proposals to assess their market potential and commercial viability. This tool uses **DistilBERT** natural language processing to evaluate project titles and proposals, providing automated scoring and categorization.

## 🚀 Features

- **AI-Powered Analysis**: Uses DistilBERT transformer model for intelligent text analysis
- **Multi-Format Support**: Accepts both PDF and text file uploads
- **Real-time Scoring**: Provides instant market potential scores (0-100)
- **Category Classification**: Automatically categorizes projects as High, Medium, or Low market potential
- **Keyword Analysis**: Evaluates projects based on trending technology keywords
- **External Market Signals**: Fetches recent news activity for project keywords to adjust scoring
- **Modern Web Interface**: Clean, responsive React frontend with Tailwind CSS
- **RESTful API**: FastAPI backend with comprehensive error handling
- **Dockerized Deployment**: Easy deployment with Docker containers

## 🏗️ Architecture

### Backend (FastAPI + Python)
- **FastAPI**: High-performance web framework for the API
- **DistilBERT**: Pre-trained transformer model for text embeddings
- **PyPDF2**: PDF text extraction capabilities
- **Torch**: PyTorch for machine learning operations
- **CORS Middleware**: Cross-origin resource sharing support

### Frontend (React + JavaScript)
- **React 18**: Modern frontend framework
- **Axios**: HTTP client for API communication
- **Tailwind CSS**: Utility-first CSS framework for styling
- **File Upload**: Support for PDF and text file uploads

### Deployment
- **Docker**: Containerized application
- **Multi-stage Build**: Optimized Docker image with Node.js and Python
- **Static File Serving**: Integrated frontend and backend serving

## 📋 Prerequisites

- **Docker** (recommended) OR
- **Python 3.9+** and **Node.js 14+** for local development

## 🚀 Quick Start with Docker

### 1. Clone the Repository
```bash
git clone https://github.com/mzrox/Market_Annalysis.git
cd Market_Annalysis
```

### 2. Build and Run with Docker
```bash
# Build the Docker image
docker build -t fyp-market-analysis .

# Run the container
docker run -p 8001:8001 fyp-market-analysis
```

### 3. Access the Application
Open your browser and navigate to: `http://localhost:8001`

## 🛠️ Local Development Setup

### Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the FastAPI server
python app.py
# or
uvicorn app:app --host 0.0.0.0 --port 8001 --reload
```

### Frontend Setup
```bash
cd frontend

# Install Node.js dependencies
npm install

# Build the React application
npm run build
```

## 📊 How It Works

### Analysis Algorithm

1. **Text Processing**: Extracts text from uploaded PDF or text files
2. **Embedding Generation**: Uses DistilBERT to create text embeddings
3. **Keyword Scoring**: Analyzes content for market-relevant keywords:
   - **High Value** (+20 points): AI, Machine Learning, Blockchain, IoT, Healthcare, FinTech, Cybersecurity
   - **Medium Value** (+10 points): Web Development, Mobile App, Cloud Computing, Data Analytics
   - **Low Value** (-10 points): Basic, Simple, Traditional technologies
4. **Complexity Analysis**: Evaluates text complexity using embedding norms
5. **Market Signal Lookup**: Searches DuckDuckGo news for dominant keywords to gauge current interest
6. **Final Scoring**: Combines keyword, complexity, and market signals (0-100 scale)
7. **Categorization**: 
   - **High** (80-100): Excellent market potential
   - **Medium** (60-79): Good market potential  
   - **Low** (0-59): Limited market potential

### API Endpoints

- `GET /` - Redirects to the frontend application
- `POST /analyze` - Analyzes uploaded file with project title
- `POST /analyze_text` - Analyzes text input directly
- `GET /app/` - Serves the React frontend

## 📁 Project Structure

```
Market_Annalysis/
├── app.py                 # FastAPI backend application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── Readme.md            # Project documentation
├── build/               # Built React application
├── frontend/            # React frontend source
│   ├── src/
│   │   ├── App.jsx      # Main React component
│   │   └── index.jsx    # React entry point
│   ├── public/
│   │   └── index.html   # HTML template
│   └── package.json     # Node.js dependencies
```

## 🔧 Configuration

### Environment Variables
The application uses default configurations but can be customized:

- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8001)

### Model Configuration
- **Model**: DistilBERT base uncased
- **Max Token Length**: 512 tokens
- **Embedding Dimension**: 768

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Usage Examples

### Example Project Analysis

**Input:**
- **Title**: "AI-Powered Healthcare Diagnosis System"
- **Proposal**: PDF containing details about machine learning algorithms for medical diagnosis

**Output:**
```json
{
  "score": 85,
  "category": "High",
  "details": "Based on keyword analysis and text complexity."
}
```

### Supported File Formats
- **PDF** (.pdf): Automatically extracts text content
- **Text** (.txt): Direct text analysis

## 🏷️ Technologies Used

- **Backend**: Python, FastAPI, PyTorch, Transformers, PyPDF2
- **Frontend**: React, JavaScript, Tailwind CSS, Axios
- **AI/ML**: DistilBERT, Natural Language Processing
- **Deployment**: Docker, Uvicorn

## ⚠️ Limitations

- Maximum file size dependent on server configuration
- PDF text extraction quality varies by file format
- Analysis is based on keyword matching and may not capture all nuances
- Model performance depends on the quality of input text

## 🔮 Future Enhancements

- [ ] Advanced ML models for more sophisticated analysis
- [ ] Industry-specific analysis categories
- [ ] Historical trend analysis
- [ ] Multi-language support
- [ ] User authentication and project history
- [ ] Market research integration
- [ ] Export analysis reports

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Authors

- **mzrox** - Initial work - [GitHub Profile](https://github.com/mzrox)

## 🙏 Acknowledgments

- Hugging Face for the DistilBERT model
- FastAPI team for the excellent web framework
- React team for the frontend framework
- All contributors and supporters of this project