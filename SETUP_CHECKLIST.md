# Setup and Verification Checklist

## Pre-Setup Requirements

### System Requirements
- [ ] Docker installed (version 20.10 or higher)
- [ ] Docker Compose installed (version 2.0 or higher)
- [ ] OpenAI API key (with credits)
- [ ] 2GB free disk space
- [ ] 4GB RAM available
- [ ] Port 8000 available

### Verification Commands
```bash
# Check Docker
docker --version
# Expected: Docker version 20.10.0 or higher

# Check Docker Compose
docker compose version
# Expected: Docker Compose version v2.0.0 or higher

# Check port availability
lsof -i :8000
# Expected: No output (port is free)
```

---

## Setup Steps

### Step 1: Environment Configuration
- [ ] Copy `.env.example` to `.env`
  ```bash
  cp .env.example .env
  ```

- [ ] Edit `.env` and set `OPENAI_API_KEY`
  ```bash
  nano .env  # or your preferred editor
  ```

- [ ] Verify API key is set correctly
  ```bash
  grep "OPENAI_API_KEY" .env
  # Should show: OPENAI_API_KEY=sk-...
  # NOT: OPENAI_API_KEY=your-openai-api-key-here
  ```

### Step 2: Directory Structure
- [ ] Verify all directories exist
  ```bash
  ls -la app/ data/ storage/ tests/
  ```

- [ ] Check sample documents
  ```bash
  ls -la data/docs/
  # Should show: leave_policy.txt, onboarding_sop.txt, it_guidelines.txt
  ```

### Step 3: Build and Launch
- [ ] Build Docker image
  ```bash
  docker compose build
  ```
  - Expected: Successful build with no errors
  - Time: ~2-5 minutes on first build

- [ ] Start the application
  ```bash
  docker compose up -d
  ```
  - Expected: Container starts successfully

- [ ] Verify container is running
  ```bash
  docker ps | grep enterprise-knowledge-assistant
  ```
  - Expected: Container status "Up"

### Step 4: Health Verification
- [ ] Wait for application startup (30 seconds)
  ```bash
  sleep 30
  ```

- [ ] Check application health
  ```bash
  curl http://localhost:8000/api/v1/health
  ```
  - Expected: `{"status": "healthy", ...}`

- [ ] Verify vector store initialization
  ```bash
  curl http://localhost:8000/api/v1/health | grep vector_store_initialized
  ```
  - Expected: `"vector_store_initialized": true`

---

## Functional Testing

### Test 1: Basic Health Check
```bash
curl -s http://localhost:8000/api/v1/health | jq .
```
**Expected Response:**
```json
{
  "status": "healthy",
  "app_name": "Enterprise Knowledge Assistant",
  "environment": "development",
  "vector_store_initialized": true,
  "timestamp": "..."
}
```
- [ ] Status is "healthy"
- [ ] Vector store is initialized
- [ ] Response time < 1 second

### Test 2: Knowledge Retrieval (RAG)
```bash
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "How many sick days do employees get?", "include_sources": true}' | jq .
```
**Verify:**
- [ ] Response contains "answer" field
- [ ] Intent is "KNOWLEDGE_RETRIEVAL"
- [ ] Sources array is present and non-empty
- [ ] Answer mentions "10 sick days"
- [ ] Response time < 10 seconds

### Test 3: Calculator Tool
```bash
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "Calculate 18% of 4500"}' | jq .
```
**Verify:**
- [ ] Intent is "CALCULATION"
- [ ] tool_used is "calculator"
- [ ] tool_result contains "810"
- [ ] Response time < 5 seconds

### Test 4: System Status Tool
```bash
curl -s http://localhost:8000/api/v1/tool/system-status | jq .
```
**Verify:**
- [ ] Response contains "status" field
- [ ] Components include "cpu", "memory", "disk", "application"
- [ ] All component statuses are reported
- [ ] Response time < 2 seconds

### Test 5: Direct Tool Access
```bash
curl -s -X POST http://localhost:8000/api/v1/tool/calculate \
  -H 'Content-Type: application/json' \
  -d '{"expression": "25% of 1200"}' | jq .
```
**Verify:**
- [ ] success is true
- [ ] result is "300.0"
- [ ] Response time < 1 second

---

## Advanced Testing

### Test 6: Complex Knowledge Query
```bash
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "Can I carry forward unused annual leave to next year? If so, how much?"}' | jq .
```
**Verify:**
- [ ] Answer mentions "5 days"
- [ ] Sources reference leave_policy.txt
- [ ] Answer explains carry-forward policy

### Test 7: Multi-Document Retrieval
```bash
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "What are the password requirements?"}' | jq .
```
**Verify:**
- [ ] Answer mentions "12 characters"
- [ ] Answer mentions uppercase, lowercase, numbers, special chars
- [ ] Sources reference it_guidelines.txt

### Test 8: Edge Case - No Match
```bash
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "What is the weather today?"}' | jq .
```
**Verify:**
- [ ] System returns an answer (doesn't crash)
- [ ] May indicate no relevant information found

### Test 9: Document Reindexing
```bash
curl -s -X POST http://localhost:8000/api/v1/ingest \
  -H 'Content-Type: application/json' \
  -d '{"force_reindex": true}' | jq .
```
**Verify:**
- [ ] Status is "success"
- [ ] documents_processed >= 3
- [ ] chunks_created > 0

---

## API Documentation Testing

### Interactive Documentation
- [ ] Visit http://localhost:8000/docs
  - Swagger UI should load
  - All endpoints should be visible
  - Try executing a request from the UI

- [ ] Visit http://localhost:8000/
  - Root endpoint returns app information
  - Links to documentation are present

---

## Logging Verification

### Check Application Logs
```bash
docker compose logs app
```
**Verify:**
- [ ] Logs are in JSON format
- [ ] No ERROR level messages (during normal operation)
- [ ] Application startup messages present
- [ ] Vector store initialization logged

### Filter Logs by Level
```bash
docker compose logs app | grep "INFO"
docker compose logs app | grep "ERROR"
```

### Follow Live Logs
```bash
docker compose logs -f app
```
- [ ] Make a request and see it logged in real-time

---

## Performance Testing

### Response Time Benchmarks
| Endpoint | Expected Response Time |
|----------|----------------------|
| /health | < 100ms |
| /ask (knowledge) | < 10s |
| /ask (calculator) | < 5s |
| /tool/calculate | < 100ms |
| /tool/system-status | < 500ms |

### Load Testing (Optional)
```bash
# Install apache bench: sudo apt-get install apache2-utils

# Test health endpoint
ab -n 100 -c 10 http://localhost:8000/api/v1/health

# Expected: All requests successful, no failures
```

---

## Error Handling Testing

### Test Invalid Input
```bash
# Empty query
curl -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": ""}'
# Expected: 422 Validation Error
```
- [ ] Returns proper error code
- [ ] Error message is descriptive

### Test Invalid Endpoint
```bash
curl http://localhost:8000/api/v1/invalid
# Expected: 404 Not Found
```
- [ ] Returns 404 status code

---

## Cleanup and Restart Testing

### Stop Application
```bash
docker compose down
```
- [ ] Container stops cleanly
- [ ] No error messages

### Restart Application
```bash
docker compose up -d
```
- [ ] Restarts successfully
- [ ] Vector store is loaded (not recreated)
- [ ] Health check passes after restart

### Clean Restart
```bash
docker compose down -v
docker compose up --build -d
```
- [ ] Rebuilds container
- [ ] Recreates vector store
- [ ] All tests pass again

---

## Troubleshooting Checklist

### Application Won't Start
- [ ] Check Docker is running: `docker ps`
- [ ] Check port 8000 is free: `lsof -i :8000`
- [ ] Check .env file exists and has OPENAI_API_KEY
- [ ] Check Docker logs: `docker compose logs app`

### Health Check Fails
- [ ] Wait longer (startup can take 30-60 seconds)
- [ ] Check OPENAI_API_KEY is valid
- [ ] Check internet connectivity (needs to reach OpenAI API)
- [ ] Check logs for errors

### Vector Store Not Initialized
- [ ] Check data/docs directory has .txt files
- [ ] Force reindex: POST to /api/v1/ingest with force_reindex=true
- [ ] Check write permissions on storage/vectorstore

### Slow Responses
- [ ] Check OpenAI API status
- [ ] Check system resources: `docker stats`
- [ ] Check network latency
- [ ] Consider reducing TOP_K_RESULTS in .env

### Incorrect Answers
- [ ] Verify document quality
- [ ] Check chunk size settings
- [ ] Force reindex to regenerate embeddings
- [ ] Review retrieved sources in response

---

## Final Verification

### Complete System Check
Run all tests in sequence:
```bash
# 1. Health
curl -s http://localhost:8000/api/v1/health | jq .status

# 2. Knowledge query
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "What is our leave policy?"}' | jq .intent

# 3. Calculator
curl -s -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "Calculate 10% of 500"}' | jq .tool_used

# 4. System status
curl -s http://localhost:8000/api/v1/tool/system-status | jq .status

# All should return successful responses
```

### Deployment Checklist
- [ ] All core features working
- [ ] All tests passing
- [ ] Documentation accessible
- [ ] Logs are structured and readable
- [ ] No critical errors in logs
- [ ] Resource usage is acceptable
- [ ] Response times are acceptable

---

## Success Criteria

**The application is successfully deployed if:**

✅ Health endpoint returns "healthy"  
✅ Vector store is initialized  
✅ Knowledge queries return relevant answers  
✅ Calculator tool works correctly  
✅ System status tool reports metrics  
✅ All API endpoints respond correctly  
✅ Logs are structured and informative  
✅ No critical errors in operation  
✅ Response times are acceptable  
✅ Documentation is accessible  

---

## Quick Reference Commands

```bash
# Start application
docker compose up -d

# Check status
docker compose ps

# View logs
docker compose logs -f app

# Stop application
docker compose down

# Rebuild and restart
docker compose up --build -d

# Health check
curl http://localhost:8000/api/v1/health

# Test query
curl -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "test query"}'

# View API docs
open http://localhost:8000/docs
```

---

**Use this checklist to verify the application is working correctly before demonstration or submission.**
