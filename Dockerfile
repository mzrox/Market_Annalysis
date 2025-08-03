FROM python:3.9-slim

WORKDIR /app

# Install Node.js for React build
RUN apt-get update && apt-get install -y nodejs npm

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy and build React app
COPY frontend ./frontend
RUN cd frontend && npm install && npm run build

# Move React build to root
RUN mv frontend/build .

# Copy FastAPI app
COPY app.py .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]