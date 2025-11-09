# SwasthaAI Architecture & Deployment Guide

## System Overview

SwasthaAI is a production-ready AI-powered healthcare consultation platform with:

- **Microservices Architecture**: Independent, scalable services for auth, AI, appointments, consultations, and notifications
- **Real-time Communication**: WebSocket-based chat and WebRTC video calls
- **AI-Powered Analysis**: Google Generative AI (Gemini) for symptom analysis
- **Multi-tenant Support**: Patient and doctor roles with different dashboards
- **Cloud-Native**: Docker containerized, Kubernetes orchestrated, GKE ready

## Services

### API Gateway (Port 8000)
Central HTTP proxy routing traffic to microservices. Handles CORS, request/response logging, and service discovery.

**Key Endpoints:**
- `POST /auth/register` → Auth Service
- `POST /auth/login` → Auth Service
- `POST /ai/analyze` → AI Service
- `GET /appointments` → Appointment Service
- `POST /appointments` → Appointment Service

### Auth Service (Port 8001)
Handles user authentication, JWT token generation, OTP verification, and password management.

**Features:**
- JWT tokens with 30-minute expiration
- Refresh tokens with 7-day expiration
- Bcrypt password hashing (12 rounds)
- OTP generation and verification
- AES-256 encryption support

### AI Service (Port 8002)
Google Generative AI integration for medical symptom analysis.

**Features:**
- Gemini model integration
- Symptom-to-condition mapping
- Recommended specialist suggestions
- Confidence scoring
- Fallback mock responses for development

### Consultation Service (Port 3001)
Real-time WebSocket-based chat and WebRTC video call handling using Socket.io.

**Features:**
- Chat message history
- Video call signaling
- ICE candidate handling
- Session management
- Prescription upload

### Appointment Service (Port 8003)
Appointment booking, scheduling, and prescription management.

**Features:**
- Slot availability tracking
- Appointment CRUD operations
- Status management (pending, confirmed, completed, cancelled)
- Prescription upload and retrieval
- Doctor scheduling

### Notification Service (Port 3002)
Email and SMS notification delivery using SendGrid and Twilio.

**Features:**
- Appointment reminders
- OTP delivery
- Prescription ready notifications
- Transactional email templates
- Mock mode for development

## Local Development Setup

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.9+
- Git

### Quick Start

\`\`\`bash
# Clone repository
git clone https://github.com/yourusername/SwasthaAI.git
cd SwasthaAI

# Copy environment template
cp .env.example .env

# Start all services
docker-compose -f backend/docker-compose.yml up -d

# Start frontend (in another terminal)
cd frontend
npm install
npm run dev

# Frontend: http://localhost:3000
# API Gateway: http://localhost:8000
# Health checks available at: http://localhost:PORT/health
\`\`\`

### Services Health Check

\`\`\`bash
# API Gateway
curl http://localhost:8000/health

# Auth Service
curl http://localhost:8001/health

# AI Service
curl http://localhost:8002/health

# Appointment Service
curl http://localhost:8003/health

# Consultation Service
curl http://localhost:3001/health

# Notification Service
curl http://localhost:3002/health
\`\`\`

## Kubernetes Deployment

### Prerequisites
- GKE cluster running Kubernetes 1.24+
- kubectl configured
- Docker registry access

### Deploy to GKE

\`\`\`bash
# Set up namespace and secrets
kubectl apply -f infra/kubernetes/config/namespace.yaml
kubectl apply -f infra/kubernetes/config/secrets.yaml

# Deploy all services
kubectl apply -f infra/kubernetes/deployments/

# Deploy ingress
kubectl apply -f infra/kubernetes/ingress/ingress.yaml

# Monitor deployment
kubectl get pods -n swastha
kubectl logs -n swastha deployment/swastha-frontend
\`\`\`

### Update Secrets in Production

\`\`\`bash
kubectl create secret generic swastha-secrets \
  --from-literal=jwt-secret="your-secret" \
  --from-literal=google-api-key="your-key" \
  --from-literal=gemini-api-key="your-key" \
  -n swastha
\`\`\`

## Environment Variables

See `.env.example` for all required variables. Critical ones for production:

- `GOOGLE_API_KEY`: Google Generative AI API key
- `GEMINI_API_KEY`: Gemini model API key
- `JWT_SECRET`: Secret key for JWT signing (min 32 chars)
- `POSTGRES_URL`: Production PostgreSQL connection
- `REDIS_URL`: Production Redis connection
- `SENDGRID_API_KEY`: SendGrid API key for emails
- `TWILIO_ACCOUNT_SID`: Twilio account for SMS

## CI/CD Pipeline

GitHub Actions workflows available:

- `.github/workflows/build.yml`: Build and test on push
- `.github/workflows/deploy.yml`: Auto-deploy to Kubernetes on main branch

## Security Checklist

- Enable HTTPS/TLS for all endpoints
- Implement rate limiting on auth endpoints
- Use environment secrets for all API keys
- Enable Row-Level Security (RLS) in PostgreSQL
- Implement CORS restrictions
- Add firewall rules for service-to-service communication
- Regular security audits and dependency updates
- Implement request logging and audit trails

## Scaling Considerations

- Frontend replicas: 2-4 (stateless)
- API Gateway replicas: 2-3 (load balanced)
- Auth Service replicas: 2-3 (stateless)
- AI Service replicas: 1-2 (GPU for inference if needed)
- Consultation Service replicas: 2-4 (WebSocket aware LB)
- Appointment Service replicas: 2-3 (stateless)
- Notification Service replicas: 1-2 (async queue pattern)

## Monitoring & Logging

- Use CloudLogging for centralized logs
- Prometheus for metrics collection
- Grafana for visualization
- Alerts for service failures and high latency
- Health check endpoints on all services

## Support & Documentation

For detailed API documentation, see individual service READMEs.
For issues, contact: support@swastha.ai
