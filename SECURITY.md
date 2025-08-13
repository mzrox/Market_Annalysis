# Security Policy

## Supported Versions

We take security seriously and provide security updates for the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

We appreciate responsible disclosure of security vulnerabilities. If you discover a security issue, please follow these steps:

### 1. **DO NOT** open a public issue

Security vulnerabilities should not be reported through public GitHub issues, discussions, or any other public forum.

### 2. Report privately

Send a detailed report to the maintainers via:
- **Email:** Create a private issue or contact the repository owner directly
- **GitHub Security Advisory:** Use GitHub's private vulnerability reporting feature

### 3. Include in your report

Please provide as much information as possible:

- **Description:** A clear description of the vulnerability
- **Impact:** What an attacker could accomplish by exploiting this vulnerability
- **Steps to Reproduce:** Detailed steps to reproduce the vulnerability
- **Proof of Concept:** If possible, include a minimal proof of concept
- **Environment:** Version information, operating system, browser (if applicable)
- **Suggested Fix:** If you have ideas for how to fix the vulnerability

### 4. Response Timeline

We will acknowledge receipt of your report within **48 hours** and provide a more detailed response within **5 business days**.

We'll keep you informed about:
- Confirmation of the issue and its severity
- Our timeline for developing a fix
- Any additional information we need
- The release of the security update

## Security Measures

### Current Security Implementations

#### Input Validation
- All user inputs are validated and sanitized
- File upload restrictions and validation
- Type checking for API endpoints
- Size limits for file uploads

#### CORS Configuration
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Should be restricted in production
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)
```

#### Error Handling
- No sensitive information exposed in error messages
- Structured error responses
- Comprehensive logging for debugging

#### Dependencies
- Regular dependency updates
- Use of well-maintained packages
- Minimal dependency footprint

### Production Security Recommendations

When deploying to production, implement these additional security measures:

#### 1. Environment Configuration
```python
# Restrict CORS origins
allow_origins=["https://yourdomain.com"]

# Set secure headers
from fastapi.middleware.trustedhost import TrustedHostMiddleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["yourdomain.com"])
```

#### 2. File Upload Security
```python
# File size limits
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# File type validation
ALLOWED_EXTENSIONS = {'.pdf', '.txt'}

# Virus scanning (recommended for production)
# Implement antivirus scanning for uploaded files
```

#### 3. Rate Limiting
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/analyze")
@limiter.limit("10/minute")  # Limit to 10 requests per minute
async def analyze_project(request: Request, ...):
    # Implementation
```

#### 4. HTTPS Configuration
- Always use HTTPS in production
- Implement HTTP Strict Transport Security (HSTS)
- Use secure cookies if implementing authentication

#### 5. Logging and Monitoring
```python
import logging
from logging.handlers import RotatingFileHandler

# Security event logging
security_logger = logging.getLogger('security')
security_handler = RotatingFileHandler('security.log', maxBytes=10485760, backupCount=5)
security_logger.addHandler(security_handler)

# Log security events
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    
    # Log suspicious activity
    if process_time > 30:  # Long processing time
        security_logger.warning(f"Long request: {request.url} took {process_time:.2f}s")
    
    return response
```

## Known Security Considerations

### 1. Model Security
- **Adversarial Inputs:** The ML model may be susceptible to adversarial inputs designed to manipulate scores
- **Model Poisoning:** If training data is compromised, model behavior could be affected
- **Inference Attacks:** Potentially possible to infer information about training data

### 2. File Processing
- **PDF Parsing:** PDF files could potentially contain malicious content
- **Memory Usage:** Large files could cause memory exhaustion
- **Processing Time:** Complex files might cause extended processing times

### 3. API Security
- **No Authentication:** Current version has no user authentication
- **Rate Limiting:** No built-in rate limiting (should be implemented)
- **Input Validation:** Limited validation on text content

## Security Best Practices for Users

### For Developers
- Keep dependencies updated regularly
- Use environment variables for sensitive configuration
- Implement proper logging and monitoring
- Regular security audits of code changes
- Use HTTPS in production environments

### For Deployment
- Use container security scanning
- Implement network security (firewalls, VPCs)
- Regular backup and disaster recovery planning
- Monitor for unusual API usage patterns
- Implement proper access controls

### For Users
- Only upload documents you trust
- Don't include sensitive information in project proposals
- Use the official deployment methods
- Report any suspicious behavior

## Dependency Security

We monitor our dependencies for known vulnerabilities using:

- **GitHub Dependabot:** Automatic dependency updates
- **Security Advisories:** GitHub security advisory monitoring
- **Regular Audits:** Periodic manual security reviews

### Current Dependencies
- **FastAPI:** Web framework with active security maintenance
- **PyTorch:** Machine learning framework from Facebook/Meta
- **Transformers:** Hugging Face library with regular updates
- **PyPDF2:** PDF processing library
- **React:** Frontend framework with security updates

## Incident Response

In case of a confirmed security incident:

1. **Immediate Response** (0-24 hours)
   - Assess and contain the vulnerability
   - Determine the scope of impact
   - Implement temporary mitigations if possible

2. **Short-term Response** (1-7 days)
   - Develop and test a permanent fix
   - Prepare security advisory
   - Coordinate with reporters

3. **Long-term Response** (1-4 weeks)
   - Release security update
   - Monitor for exploitation attempts
   - Post-incident review and improvements

## Security Disclosure Timeline

- **Day 0:** Vulnerability reported
- **Day 1-2:** Initial acknowledgment and assessment
- **Day 3-7:** Investigation and fix development
- **Day 7-14:** Testing and validation
- **Day 14-21:** Security release preparation
- **Day 21+:** Public disclosure (after fix is available)

## Contact Information

For security-related concerns:
- **Primary:** Open a private security advisory on GitHub
- **Email:** Contact repository maintainers directly
- **PGP:** Public keys available upon request

---

**Note:** This security policy applies to the main branch and officially supported releases. Third-party forks and modifications are not covered by this policy.

Thank you for helping keep the FYP Market Analysis Tool secure! 🔒
