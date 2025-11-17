#!/bin/bash
# Quick start script for local development

echo "🚀 Starting ML Image Classifier App..."
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker and Docker Compose found"
echo ""
echo "Building and starting containers..."
echo ""

# Start Docker Compose
docker-compose up --build

# The script will keep running until you press Ctrl+C
