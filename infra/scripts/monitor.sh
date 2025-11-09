#!/bin/bash
# Monitoring script

NAMESPACE="swastha"

echo "SwasthaAI Monitoring Dashboard"
echo "=============================="
echo ""

echo "Pod Status:"
kubectl get pods -n $NAMESPACE

echo ""
echo "Service Status:"
kubectl get svc -n $NAMESPACE

echo ""
echo "Recent Events:"
kubectl get events -n $NAMESPACE --sort-by='.lastTimestamp' | tail -10

echo ""
echo "Deployment Status:"
kubectl get deployments -n $NAMESPACE
