# Deployment Guide

This guide provides comprehensive instructions for deploying the FYP Market Analysis Tool in various environments.

## 🐳 Docker Deployment (Recommended)

### Prerequisites
- Docker installed on your system
- At least 2GB of available RAM
- 2GB of available disk space

### Quick Deployment

1. **Clone the Repository**
   ```bash
   git clone https://github.com/mzrox/Market_Annalysis.git
   cd Market_Annalysis
   ```

2. **Build and Run**
   ```bash
   # Build the Docker image
   docker build -t fyp-market-analysis .
   
   # Run the container
   docker run -d -p 8000:8000 --name fyp-analysis fyp-market-analysis
   ```

3. **Access the Application**
   Open your browser and go to: `http://localhost:8000`

### Docker Compose (Optional)

Create a `docker-compose.yml` file for easier management:

```yaml
version: '3.8'

services:
  fyp-analysis:
    build: .
    ports:
      - "8000:8000"
    environment:
      - HOST=0.0.0.0
      - PORT=8000
    restart: unless-stopped
    volumes:
      - ./logs:/app/logs  # Optional: for persistent logging
```

Run with Docker Compose:
```bash
docker-compose up -d
```

## ☁️ Cloud Deployment

### AWS Deployment

#### Option 1: AWS ECS (Elastic Container Service)

1. **Push to ECR**
   ```bash
   # Create ECR repository
   aws ecr create-repository --repository-name fyp-market-analysis
   
   # Get login token
   aws ecr get-login-password --region us-west-2 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-west-2.amazonaws.com
   
   # Tag and push
   docker tag fyp-market-analysis:latest <account-id>.dkr.ecr.us-west-2.amazonaws.com/fyp-market-analysis:latest
   docker push <account-id>.dkr.ecr.us-west-2.amazonaws.com/fyp-market-analysis:latest
   ```

2. **Create ECS Task Definition**
   ```json
   {
     "family": "fyp-market-analysis",
     "networkMode": "awsvpc",
     "requiresCompatibilities": ["FARGATE"],
     "cpu": "1024",
     "memory": "2048",
     "executionRoleArn": "arn:aws:iam::<account-id>:role/ecsTaskExecutionRole",
     "containerDefinitions": [
       {
         "name": "fyp-analysis",
         "image": "<account-id>.dkr.ecr.us-west-2.amazonaws.com/fyp-market-analysis:latest",
         "portMappings": [
           {
             "containerPort": 8000,
             "protocol": "tcp"
           }
         ],
         "essential": true,
         "logConfiguration": {
           "logDriver": "awslogs",
           "options": {
             "awslogs-group": "/ecs/fyp-market-analysis",
             "awslogs-region": "us-west-2",
             "awslogs-stream-prefix": "ecs"
           }
         }
       }
     ]
   }
   ```

#### Option 2: AWS EC2

1. **Launch EC2 Instance**
   - Use Amazon Linux 2 or Ubuntu 20.04
   - Minimum: t3.medium (2 vCPU, 4GB RAM)
   - Security Group: Allow HTTP (80), HTTPS (443), SSH (22)

2. **Install Docker**
   ```bash
   # Amazon Linux 2
   sudo yum update -y
   sudo yum install -y docker
   sudo service docker start
   sudo usermod -a -G docker ec2-user
   
   # Ubuntu
   sudo apt update
   sudo apt install -y docker.io
   sudo systemctl start docker
   sudo systemctl enable docker
   sudo usermod -a -G docker ubuntu
   ```

3. **Deploy Application**
   ```bash
   git clone https://github.com/mzrox/Market_Annalysis.git
   cd Market_Annalysis
   docker build -t fyp-market-analysis .
   docker run -d -p 80:8000 --restart unless-stopped fyp-market-analysis
   ```

### Google Cloud Platform (GCP)

#### Cloud Run Deployment

1. **Enable APIs**
   ```bash
   gcloud services enable cloudbuild.googleapis.com run.googleapis.com
   ```

2. **Build and Deploy**
   ```bash
   # Build with Cloud Build
   gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/fyp-market-analysis
   
   # Deploy to Cloud Run
   gcloud run deploy fyp-market-analysis \
     --image gcr.io/YOUR_PROJECT_ID/fyp-market-analysis \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --memory 2Gi \
     --cpu 1
   ```

### Heroku Deployment

1. **Install Heroku CLI**
   ```bash
   # macOS
   brew tap heroku/brew && brew install heroku
   
   # Ubuntu
   sudo snap install --classic heroku
   ```

2. **Deploy to Heroku**
   ```bash
   # Login to Heroku
   heroku login
   
   # Create app
   heroku create fyp-market-analysis
   
   # Set stack to container
   heroku stack:set container
   
   # Deploy
   git push heroku main
   ```

3. **Configure Heroku**
   Create a `heroku.yml` file:
   ```yaml
   build:
     docker:
       web: Dockerfile
   run:
     web: uvicorn app:app --host 0.0.0.0 --port $PORT
   ```

## 🖥️ Local Production Setup

### Prerequisites
- Python 3.9+
- Node.js 14+
- Nginx (recommended for reverse proxy)

### Setup Steps

1. **Prepare Environment**
   ```bash
   # Clone repository
   git clone https://github.com/mzrox/Market_Annalysis.git
   cd Market_Annalysis
   
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate  # Windows
   
   # Install Python dependencies
   pip install -r requirements.txt
   ```

2. **Build Frontend**
   ```bash
   cd frontend
   npm install
   npm run build
   cd ..
   ```

3. **Configure Service (Linux)**
   Create `/etc/systemd/system/fyp-analysis.service`:
   ```ini
   [Unit]
   Description=FYP Market Analysis Tool
   After=network.target
   
   [Service]
   Type=simple
   User=fyp-user
   WorkingDirectory=/opt/fyp-market-analysis
   Environment=PATH=/opt/fyp-market-analysis/venv/bin
   ExecStart=/opt/fyp-market-analysis/venv/bin/uvicorn app:app --host 0.0.0.0 --port 8000
   Restart=always
   RestartSec=10
   
   [Install]
   WantedBy=multi-user.target
   ```

4. **Configure Nginx**
   Create `/etc/nginx/sites-available/fyp-analysis`:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
       
       # Optional: Serve static files directly
       location /static/ {
           alias /opt/fyp-market-analysis/build/static/;
           expires 1y;
           add_header Cache-Control "public, immutable";
       }
   }
   ```

5. **Enable and Start Services**
   ```bash
   # Enable Nginx site
   sudo ln -s /etc/nginx/sites-available/fyp-analysis /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   
   # Start application service
   sudo systemctl enable fyp-analysis
   sudo systemctl start fyp-analysis
   ```

## 🔒 Security Considerations

### Production Security Checklist

- [ ] **HTTPS**: Always use SSL/TLS in production
- [ ] **CORS**: Restrict origins to your domain only
- [ ] **File Upload Limits**: Set appropriate file size limits
- [ ] **Rate Limiting**: Implement API rate limiting
- [ ] **Input Validation**: Validate all user inputs
- [ ] **Error Handling**: Don't expose internal errors to users
- [ ] **Logging**: Log security events and API usage
- [ ] **Updates**: Keep dependencies updated

### Example Security Configuration

```python
# In app.py - Production security settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Restrict origins
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Add file size limit
from fastapi import FastAPI, UploadFile, File, HTTPException

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

@app.post("/analyze")
async def analyze_project(title: str = Form(...), proposal: UploadFile = File(...)):
    # Check file size
    if proposal.size > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large")
    
    # Rest of the function...
```

## 📊 Monitoring and Maintenance

### Health Monitoring

Add health check endpoint:
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0"
    }
```

### Logging Configuration

```python
import logging
from logging.handlers import RotatingFileHandler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        RotatingFileHandler('app.log', maxBytes=10485760, backupCount=5),
        logging.StreamHandler()
    ]
)
```

### Docker Health Check

Add to Dockerfile:
```dockerfile
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
```

## 🔧 Performance Optimization

### Production Optimizations

1. **Use Gunicorn for Production**
   ```bash
   pip install gunicorn
   gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

2. **Enable Caching**
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=128)
   def get_text_embedding(text: str):
       # Cache embeddings for repeated text
       pass
   ```

3. **Use CDN for Static Files**
   - Configure nginx to serve static files
   - Use CloudFlare or AWS CloudFront for global distribution

## 🚨 Troubleshooting

### Common Issues

**Docker Build Fails**
```bash
# Clear Docker cache
docker system prune -a
docker build --no-cache -t fyp-market-analysis .
```

**Out of Memory Errors**
- Increase Docker memory allocation
- Use smaller model or implement model caching
- Add swap space on Linux systems

**Port Already in Use**
```bash
# Find and kill process using port 8000
sudo lsof -i :8000
sudo kill -9 <PID>
```

**Model Download Issues**
- Ensure internet connectivity
- Pre-download models in Docker build
- Use model caching

### Getting Help

- Check the logs: `docker logs <container-name>`
- Review the [API Documentation](API_DOCUMENTATION.md)
- Create an issue on [GitHub](https://github.com/mzrox/Market_Annalysis/issues)

---

This deployment guide covers the most common deployment scenarios. Choose the option that best fits your infrastructure and requirements.
