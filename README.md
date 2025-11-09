# SwasthaAI – Scalable AI-Powered Healthcare Consultation System

A production-ready full-stack monorepo for an AI-driven healthcare platform featuring secure authentication, dual dashboards (Patient/Doctor), AI-powered symptom analysis using Google Generative AI (Gemini), real-time chat/video consultations, appointment management, and notification services.

## Technology Stack

- **Frontend**: Next.js 15 + TypeScript + Tailwind CSS
- **Backend**: FastAPI (Python) + Node.js (Socket.io/WebRTC) microservices
- **Database**: PostgreSQL + Redis
- **AI**: Google Generative AI (Gemini)
- **Infrastructure**: Docker + Kubernetes (GKE)

## Project Structure

\`\`\`
SwasthaAI/
├── frontend/              # Next.js 15 application
├── backend/               # FastAPI & Node.js microservices
│   ├── api_gateway/
│   ├── auth_service/
│   ├── ai_service/
│   ├── consultation_service/
│   ├── appointment_service/
│   └── notification_service/
├── infra/                 # Kubernetes & Docker configuration
├── tests/                 # Test suites
├── docs/                  # Documentation
├── .github/workflows/     # CI/CD pipelines
└── .env.example          # Environment template
\`\`\`

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.9+
- Kubernetes cluster (GKE)

### Local Development

\`\`\`bash
# Clone repository
git clone https://github.com/yourusername/swastha-ai.git
cd SwasthaAI

# Copy environment variables
cp .env.example .env

# Start all services with Docker Compose
docker-compose -f backend/docker-compose.yml up -d

# Install frontend dependencies
cd frontend && npm install

# Start development server
npm run dev

# Install backend dependencies
cd ../backend && pip install -r requirements.txt
\`\`\`

### Environment Variables

Create a `.env` file at the repository root with the following variables. See `.env.example` for complete list.

\`\`\`bash
GOOGLE_API_KEY=your-google-api-key
GEMINI_API_KEY=your-gemini-api-key
JWT_SECRET=your-jwt-secret
POSTGRES_URL=your-postgres-url
REDIS_URL=your-redis-url
\`\`\`

## Key Features

- **Dual Dashboards**: Patient and Doctor interfaces with personalized views
- **AI Symptom Analysis**: Powered by Google Generative AI (Gemini)
- **Real-time Consultations**: Chat and video calls with Socket.io/WebRTC
- **Appointment Management**: Scheduling, confirmation, and prescriptions
- **Secure Authentication**: JWT + OTP verification with AES-256 encryption
- **Smart Notifications**: Email, SMS, and push alerts
- **HIPAA-Minded**: Secure data handling and compliance patterns

## API Gateway Endpoints

| Method | Endpoint | Service |
|--------|----------|---------|
| POST | /auth/register | auth_service |
| POST | /auth/login | auth_service |
| POST | /auth/otp/verify | auth_service |
| POST | /ai/analyze | ai_service |
| GET | /appointments | appointment_service |
| POST | /appointments | appointment_service |
| WS | /consult/connect | consultation_service |

## Deployment

### Kubernetes Deployment

\`\`\`bash
kubectl apply -f infra/kubernetes/
\`\`\`

### Docker Compose (Development)

\`\`\`bash
docker-compose -f backend/docker-compose.yml up
\`\`\`

## Security Considerations

- Never commit `.env` files with real secrets
- All API keys must be loaded from environment variables
- Google Generative AI calls are server-side only
- Implement rate limiting on authentication endpoints
- Use HTTPS in production
- Enable CORS only for trusted domains

## Contributing

Contributions are welcome! Please submit PRs to the main repository.

## License

MIT License – See LICENSE for details.
