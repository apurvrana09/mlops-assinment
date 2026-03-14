#!/bin/bash

# Quick Start Script for Enterprise Knowledge Assistant
# This script sets up and runs the application

set -e  # Exit on error

echo "======================================================="
echo "  Enterprise Knowledge Assistant - Quick Start"
echo "======================================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker and Docker Compose are installed"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    cp .env.example .env
    echo ""
    echo "📝 IMPORTANT: Please edit .env and add your OPENAI_API_KEY"
    echo "   Run: nano .env (or your preferred editor)"
    echo ""
    echo "   Then run this script again."
    exit 1
fi

# Check if OPENAI_API_KEY is set
if grep -q "your-openai-api-key-here" .env; then
    echo "❌ Please set your OPENAI_API_KEY in .env file"
    echo "   Edit .env and replace 'your-openai-api-key-here' with your actual API key"
    exit 1
fi

if ! grep -q "OPENAI_API_KEY=sk-" .env; then
    echo "⚠️  OPENAI_API_KEY may not be set correctly in .env"
    echo "   Make sure it starts with 'sk-'"
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "✅ Configuration file found"
echo ""

# Create necessary directories
echo "📁 Creating storage directories..."
mkdir -p storage/vectorstore
mkdir -p data/docs

echo "✅ Directories created"
echo ""

# Build and start containers
echo "🐳 Building and starting Docker containers..."
echo "   This may take a few minutes on first run..."
echo ""

docker compose up --build -d

echo ""
echo "⏳ Waiting for application to start..."
sleep 10

# Check if container is running
if ! docker ps | grep -q enterprise-knowledge-assistant; then
    echo "❌ Container failed to start. Check logs:"
    echo "   docker compose logs app"
    exit 1
fi

echo "✅ Container is running"
echo ""

# Wait for health check
echo "🔍 Checking application health..."
max_attempts=30
attempt=0

while [ $attempt -lt $max_attempts ]; do
    if curl -s http://localhost:8000/api/v1/health > /dev/null 2>&1; then
        echo "✅ Application is healthy!"
        break
    fi
    
    attempt=$((attempt + 1))
    echo "   Attempt $attempt/$max_attempts - waiting..."
    sleep 2
done

if [ $attempt -eq $max_attempts ]; then
    echo "❌ Application failed health check. Check logs:"
    echo "   docker compose logs app"
    exit 1
fi

echo ""
echo "======================================================="
echo "  🎉 Enterprise Knowledge Assistant is running!"
echo "======================================================="
echo ""
echo "📍 Access points:"
echo "   - API Documentation: http://localhost:8000/docs"
echo "   - Health Check:      http://localhost:8000/api/v1/health"
echo "   - Root Endpoint:     http://localhost:8000"
echo ""
echo "🧪 Test with a sample query:"
echo "   curl -X POST http://localhost:8000/api/v1/ask \\"
echo "     -H 'Content-Type: application/json' \\"
echo "     -d '{\"query\": \"What is our sick leave policy?\"}'"
echo ""
echo "📊 View logs:"
echo "   docker compose logs -f app"
echo ""
echo "🛑 Stop the application:"
echo "   docker compose down"
echo ""
echo "📚 For more information, see:"
echo "   - README.md"
echo "   - API_TESTING_GUIDE.md"
echo "   - ARCHITECTURE.md"
echo ""
echo "======================================================="
