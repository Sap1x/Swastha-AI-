#!/bin/bash
# Deploy script for Kubernetes

set -e

NAMESPACE="swastha"
REGISTRY="${DOCKER_REGISTRY:-docker.io}"

echo "Deploying SwasthaAI to Kubernetes cluster..."

# Create namespace
echo "Creating namespace..."
kubectl apply -f infra/kubernetes/config/namespace.yaml

# Apply secrets
echo "Applying secrets..."
kubectl apply -f infra/kubernetes/config/secrets.yaml

# Deploy services
echo "Deploying services..."
kubectl apply -f infra/kubernetes/deployments/

# Deploy ingress
echo "Deploying ingress..."
kubectl apply -f infra/kubernetes/ingress/ingress.yaml

echo "Deployment complete! Check status with:"
echo "kubectl get pods -n $NAMESPACE"
echo "kubectl get services -n $NAMESPACE"
