# 📚 Document Ingestion Guide

## Quick Start

After starting the application with `docker compose up -d`, ingest the documents using one of these methods:

### Method 1: Automated Script (Recommended)

**Linux/Mac:**
```bash
./ingest_documents.sh
```

**Windows:**
```cmd
ingest_documents.bat
```

### Method 2: Manual Commands

Copy and paste these commands **one at a time** with 5-second waits between each:

```bash
# 1. Ingest leave policy
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"file_path": "./data/docs/leave_policy.txt", "force_reindex": true}'

# Wait 5 seconds

# 2. Ingest onboarding SOP
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"file_path": "./data/docs/onboarding_sop.txt", "force_reindex": true}'

# Wait 5 seconds

# 3. Ingest IT guidelines
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"file_path": "./data/docs/it_guidelines.txt", "force_reindex": true}'
```

## Verify Ingestion

```bash
curl http://localhost:8000/api/v1/health
```

Look for: `"vector_store_initialized": true`

## Test RAG System

```bash
# Test leave policy
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What is our sick leave policy?"}'

# Test onboarding
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the onboarding steps?"}'

# Test IT guidelines
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the password requirements?"}'
```

## Complete Startup Sequence

```bash
# 1. Start application
docker compose up -d

# 2. Wait 10 seconds for startup
sleep 10

# 3. Run ingestion script
./ingest_documents.sh

# 4. Test the system
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What is our leave policy?"}'
```

## Files Created

- `ingest_documents.sh` - Linux/Mac ingestion script
- `ingest_documents.bat` - Windows ingestion script  
- `INGESTION_COMMANDS.md` - Manual curl commands reference
- `HOW_TO_INGEST.md` - This guide

## Troubleshooting

**Container restarts during ingestion:**
- Ingest documents one at a time
- Wait 5 seconds between each document
- Documents are memory-intensive to process

**"Using existing index" message:**
- Use `"force_reindex": true` to rebuild
- Or delete `./storage/vectorstore/` folder first

**Check container health:**
```bash
docker ps
docker compose logs app --tail=50
```
