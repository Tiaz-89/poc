#!/usr/bin/env bash
# Mirrors the steps from order-api-deploy build #1143.
set -euo pipefail

kubectl apply -f k8s/deployment.yaml
kubectl rollout status deployment/order-api -n staging --timeout=180s
kubectl get pods -n staging -l app=order-api
kubectl logs -n staging -l app=order-api --tail=10
