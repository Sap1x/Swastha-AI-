#!/bin/bash
# Build script for Docker images

set -e

echo "Building SwasthaAI Docker images..."

# Backend services
echo "Building API Gateway..."
docker build -t swastha/api-gateway:latest ./backend/api_gateway

echo "Building Auth Service..."
docker build -t swastha/auth-service:latest ./backend/auth_service

echo "Building AI Service..."
docker build -t swastha/ai-service:latest ./backend/ai_service

echo "Building Appointment Service..."
docker build -t swastha/appointment-service:latest ./backend/appointment_service

echo "Building Consultation Service..."
docker build -t swastha/consultation-service:latest ./backend/consultation_service

echo "Building Notification Service..."
docker build -t swastha/notification-service:latest ./backend/notification_service

# Frontend
echo "Building Frontend..."
docker build -t swastha/frontend:latest ./frontend

echo "All images built successfully!"
