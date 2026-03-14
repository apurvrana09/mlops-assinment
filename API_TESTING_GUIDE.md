# API Testing Guide

Complete guide for testing the Enterprise Knowledge Assistant API.

## Quick Start Test

```bash
# 1. Check if application is running
curl http://localhost:8000/api/v1/health

# Expected response:
{
  "status": "healthy",
  "app_name": "Enterprise Knowledge Assistant",
  "environment": "development",
  "vector_store_initialized": true,
  "timestamp": "2026-03-13T10:30:00Z"
}
```

## Test Scenarios

### Scenario 1: Knowledge Retrieval (RAG)

**Query about leave policy:**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How many sick days do employees get per year?",
    "include_sources": true
  }'
```

**Expected Response:**
```json
{
  "answer": "According to the company leave policy, employees receive 10 sick days per year...",
  "intent": "KNOWLEDGE_RETRIEVAL",
  "sources": [
    {
      "document": "leave_policy.txt",
      "content": "Employees receive 10 sick days per year...",
      "score": 0.85
    }
  ],
  "tool_used": null,
  "tool_result": null,
  "timestamp": "2026-03-13T10:30:00Z"
}
```

### Scenario 2: Complex Knowledge Query

**Query about onboarding:**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What happens on the first day of employee onboarding?",
    "include_sources": true
  }'
```

### Scenario 3: Calculator Tool

**Percentage calculation:**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Calculate 18% GST on 4500 rupees"
  }'
```

**Expected Response:**
```json
{
  "answer": "18% of 4500 equals 810...",
  "intent": "CALCULATION",
  "sources": null,
  "tool_used": "calculator",
  "tool_result": "18.0% of 4500.0 = 810.0",
  "timestamp": "2026-03-13T10:30:00Z"
}
```

**Direct calculator access:**

```bash
curl -X POST http://localhost:8000/api/v1/tool/calculate \
  -H "Content-Type: application/json" \
  -d '{
    "expression": "25% of 1200"
  }'
```

**Alternative calculator expressions:**

```bash
# Simple math
curl -X POST http://localhost:8000/api/v1/tool/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression": "(100 + 50) * 2"}'

# Division
curl -X POST http://localhost:8000/api/v1/tool/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression": "1000 / 4"}'
```

### Scenario 4: System Status Tool

**Check system health:**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the current system status?"
  }'
```

**Direct system status access:**

```bash
curl http://localhost:8000/api/v1/tool/system-status
```

**Expected Response:**
```json
{
  "status": "healthy",
  "components": {
    "cpu": {
      "usage_percent": 25.5,
      "status": "healthy"
    },
    "memory": {
      "usage_percent": 45.2,
      "available_gb": 12.5,
      "status": "healthy"
    },
    "disk": {
      "usage_percent": 60.1,
      "free_gb": 150.3,
      "status": "healthy"
    },
    "application": {
      "process_memory_mb": 256.8,
      "vector_store_initialized": true,
      "status": "healthy"
    }
  },
  "timestamp": "2026-03-13T10:30:00Z"
}
```

### Scenario 5: Multi-Source Query

**Query requiring retrieval and reasoning:**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Based on company policy, can I carry forward unused annual leave to next year? If so, how much?",
    "include_sources": true
  }'
```

### Scenario 6: IT Policy Query

**Password requirements:**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the password requirements according to IT policy?",
    "include_sources": true
  }'
```

### Scenario 7: Document Reindexing

**Force reindex all documents:**

```bash
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "force_reindex": true
  }'
```

**Expected Response:**
```json
{
  "status": "success",
  "documents_processed": 3,
  "chunks_created": 45,
  "message": "Documents ingested successfully"
}
```

## Complete Test Suite

Run all tests in sequence:

```bash
#!/bin/bash
# test_suite.sh

echo "=== Enterprise Knowledge Assistant Test Suite ==="

echo -e "\n1. Health Check"
curl -s http://localhost:8000/api/v1/health | jq .

echo -e "\n2. Leave Policy Query"
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "How many sick days do employees get?"}' | jq .

echo -e "\n3. Calculator Test"
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "Calculate 15% of 2000"}' | jq .

echo -e "\n4. System Status"
curl -s http://localhost:8000/api/v1/tool/system-status | jq .

echo -e "\n5. Onboarding Query"
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the onboarding process?"}' | jq .

echo -e "\n=== Test Suite Complete ==="
```

## Python Test Script

```python
#!/usr/bin/env python3
"""
test_api_calls.py
Programmatic API testing
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    response = requests.get(f"{BASE_URL}/api/v1/health")
    print(f"Health: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_ask(query):
    """Test ask endpoint"""
    response = requests.post(
        f"{BASE_URL}/api/v1/ask",
        json={"query": query, "include_sources": True}
    )
    print(f"\nQuery: {query}")
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Intent: {result.get('intent')}")
    print(f"Answer: {result.get('answer')}")
    if result.get('tool_used'):
        print(f"Tool Used: {result.get('tool_used')}")
    return result

def test_calculator(expression):
    """Test calculator tool"""
    response = requests.post(
        f"{BASE_URL}/api/v1/tool/calculate",
        json={"expression": expression}
    )
    print(f"\nExpression: {expression}")
    print(f"Result: {response.json()}")

if __name__ == "__main__":
    # Run tests
    test_health()
    
    test_ask("What is our annual leave policy?")
    test_ask("How many sick days can I take?")
    test_ask("Calculate 18% of 5000")
    test_ask("What is the system health?")
    test_ask("What are password requirements?")
    
    test_calculator("25% of 1500")
    test_calculator("(100 + 200) * 3")
```

## Expected Test Queries with Intents

| Query | Expected Intent | Expected Action |
|-------|----------------|-----------------|
| "What is our leave policy?" | KNOWLEDGE_RETRIEVAL | RAG retrieval |
| "How many vacation days do I get?" | KNOWLEDGE_RETRIEVAL | RAG retrieval |
| "Calculate 18% of 4500" | CALCULATION | Calculator tool |
| "What is 25% of 1200?" | CALCULATION | Calculator tool |
| "Check system status" | SYSTEM_STATUS | System status tool |
| "What is the server health?" | SYSTEM_STATUS | System status tool |
| "What are password requirements?" | KNOWLEDGE_RETRIEVAL | RAG retrieval |
| "Summarize onboarding process" | KNOWLEDGE_RETRIEVAL | RAG retrieval |
| "Hello, how are you?" | GENERAL | Direct LLM response |

## Performance Testing

**Concurrent requests:**

```bash
# Install apache bench
# Ubuntu: sudo apt-get install apache2-utils
# Mac: brew install httpd

# Test with 100 requests, 10 concurrent
ab -n 100 -c 10 -p query.json -T 'application/json' \
  http://localhost:8000/api/v1/health
```

**query.json:**
```json
{"query": "What is our leave policy?"}
```

## Error Testing

**Invalid query (empty):**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": ""}'
# Expected: 422 Validation Error
```

**Invalid endpoint:**

```bash
curl http://localhost:8000/api/v1/invalid
# Expected: 404 Not Found
```

**Missing API key (in .env):**
```bash
# Remove OPENAI_API_KEY from .env and restart
# Expected: Application fails to start with clear error
```

## Interactive API Documentation

Visit http://localhost:8000/docs for interactive Swagger UI where you can:
- View all endpoints
- Test requests directly
- See request/response schemas
- Download OpenAPI specification

## Monitoring Test Results

**Check logs:**

```bash
# Docker compose logs
docker compose logs -f app

# Filter for specific module
docker compose logs app | grep "app.agents.nodes"

# Filter for errors
docker compose logs app | grep ERROR
```

**Expected log patterns:**

```json
{"time": "2026-03-13 10:30:00", "level": "INFO", "module": "app.api.routes", "message": "Received query: What is our leave policy?"}
{"time": "2026-03-13 10:30:01", "level": "INFO", "module": "app.agents.nodes", "message": "Classified intent: KNOWLEDGE_RETRIEVAL"}
{"time": "2026-03-13 10:30:02", "level": "INFO", "module": "app.rag.retriever", "message": "Retrieved 3 results"}
{"time": "2026-03-13 10:30:03", "level": "INFO", "module": "app.agents.nodes", "message": "Answer generated successfully"}
```

## Troubleshooting

**Application not responding:**
```bash
docker ps  # Check if container is running
docker compose logs app  # Check logs
curl http://localhost:8000/api/v1/health  # Test connectivity
```

**Incorrect answers:**
```bash
# Check if vector store is initialized
curl http://localhost:8000/api/v1/health | jq '.vector_store_initialized'

# Force reindex
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"force_reindex": true}'
```

**Tool not working:**
```bash
# Check tool configuration
cat .env | grep ENABLE_TOOL

# Test tool directly
curl http://localhost:8000/api/v1/tool/system-status
curl -X POST http://localhost:8000/api/v1/tool/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression": "1+1"}'
```
