#!/bin/bash

# Document Ingestion Script
# Run this after the application is up and running
# Usage: ./ingest_documents.sh

echo "=================================================="
echo "Enterprise Knowledge Assistant - Data Ingestion"
echo "=================================================="
echo ""

# Configuration
API_URL="http://localhost:8000/api/v1"
WAIT_TIME=5

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if application is running
echo "Checking if application is running..."
if ! curl -s "${API_URL}/health" > /dev/null 2>&1; then
    echo -e "${RED}❌ Error: Application is not running!${NC}"
    echo "Please start the application first with: docker compose up -d"
    exit 1
fi
echo -e "${GREEN}✓ Application is running${NC}"
echo ""

# Document list
DOCUMENTS=(
    "./data/docs/leave_policy.txt"
    "./data/docs/onboarding_sop.txt"
    "./data/docs/it_guidelines.txt"
)

# Function to ingest a single document
ingest_document() {
    local file_path=$1
    local doc_name=$(basename "$file_path")
    
    echo -e "${YELLOW}Ingesting: ${doc_name}${NC}"
    
    response=$(curl -s -X POST "${API_URL}/ingest" \
        -H "Content-Type: application/json" \
        -d "{\"file_path\": \"${file_path}\", \"force_reindex\": true}")
    
    # Check if response contains "success"
    if echo "$response" | grep -q '"status": "success"'; then
        docs_processed=$(echo "$response" | grep -o '"documents_processed": [0-9]*' | grep -o '[0-9]*')
        chunks_created=$(echo "$response" | grep -o '"chunks_created": [0-9]*' | grep -o '[0-9]*')
        message=$(echo "$response" | grep -o '"message": "[^"]*"' | cut -d'"' -f4)
        echo -e "${GREEN}✓ ${message}${NC}"
        echo "  Documents: ${docs_processed}, Chunks: ${chunks_created}"
    else
        echo -e "${RED}✗ Failed${NC}"
        echo "Response: $response"
    fi
    
    echo ""
}

# Ingest all documents
echo "Starting document ingestion (one at a time)..."
echo ""

for doc in "${DOCUMENTS[@]}"; do
    ingest_document "$doc"
    echo "Waiting ${WAIT_TIME} seconds before next document..."
    sleep $WAIT_TIME
done

# Final status check
echo "=================================================="
echo "Checking final vector store status..."
echo ""

health=$(curl -s "${API_URL}/health")
if echo "$health" | grep -q '"vector_store_initialized": true'; then
    echo -e "${GREEN}✓ Vector store is initialized${NC}"
else
    echo -e "${RED}✗ Vector store not initialized${NC}"
fi

echo ""
echo "=================================================="
echo "Ingestion Complete!"
echo "=================================================="
echo ""
echo "Test the RAG system with:"
echo "  curl -X POST ${API_URL}/ask \\"
echo "    -H 'Content-Type: application/json' \\"
echo "    -d '{\"query\": \"What is our leave policy?\"}'"
echo ""
