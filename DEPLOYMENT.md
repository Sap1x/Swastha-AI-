# SwasthaAI Deployment Guide

## Prerequisites
- Docker and Docker Compose
- Kubernetes cluster (for production)
- kubectl configured
- GitHub Actions enabled

## Local Development

### Using Docker Compose
\`\`\`bash
docker-compose -f docker-compose.yml up
\`\`\`

Services will be available at:
- Frontend: http://localhost:3000
- API Gateway: http://localhost:8000
- Auth Service: http://localhost:8001
- AI Service: http://localhost:8002
- Appointment Service: http://localhost:8003
- Notification Service: http://localhost:8004

## Production Deployment

### Build Docker Images
\`\`\`bash
docker build -t swasthaai/frontend:latest ./frontend
docker build -t swasthaai/api-gateway:latest ./backend
\`\`\`

### Deploy to Kubernetes
\`\`\`bash
# Create namespace
kubectl create namespace swasthaai

# Create secrets
kubectl create secret generic db-credentials \
  --from-literal=url='postgresql://...' \
  -n swasthaai

# Apply configurations
kubectl apply -f infra/kubernetes/ -n swasthaai

# Check deployment status
kubectl get pods -n swasthaai
kubectl logs -f deployment/api-gateway -n swasthaai
\`\`\`

### Setup Ingress
\`\`\`bash
# Install NGINX Ingress Controller
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm install nginx-ingress ingress-nginx/ingress-nginx

# Apply ingress configuration
kubectl apply -f infra/kubernetes/ingress/ingress.yaml
\`\`\`

## Monitoring and Scaling

### View Logs
\`\`\`bash
kubectl logs -f deployment/api-gateway -n swasthaai
\`\`\`

### Scale Services
\`\`\`bash
kubectl scale deployment api-gateway --replicas=5 -n swasthaai
\`\`\`

### Port Forwarding (Local Testing)
\`\`\`bash
kubectl port-forward svc/api-gateway 8000:8000 -n swasthaai
\`\`\`

## Environment Variables

Create `.env` file with:
\`\`\`
DATABASE_URL=postgresql://user:pass@localhost/db
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key-here
TWILIO_ACCOUNT_SID=...
TWILIO_AUTH_TOKEN=...
SENDGRID_API_KEY=...
\`\`\`

## CI/CD Pipeline

The GitHub Actions workflow automatically:
1. Builds and tests code
2. Builds Docker images
3. Pushes to registry
4. Deploys to Kubernetes
5. Performs health checks
