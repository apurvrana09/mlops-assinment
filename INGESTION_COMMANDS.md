# Document Ingestion Commands
# Copy and paste these commands one at a time after the application starts

# 1. Check if application is running
curl http://localhost:8000/api/v1/health

# 2. Ingest leave policy document
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"file_path": "./data/docs/leave_policy.txt", "force_reindex": false}'

# Wait 5 seconds, then:

# 3. Ingest onboarding SOP document
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"file_path": "./data/docs/onboarding_sop.txt", "force_reindex": false}'

# Wait 5 seconds, then:

# 4. Ingest IT guidelines document
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"file_path": "./data/docs/it_guidelines.txt", "force_reindex": false}'

# 5. Verify all documents are loaded
curl http://localhost:8000/api/v1/health

# 6. Test RAG with a question
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What is our sick leave policy?"}'

# 7. Test with onboarding question
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the onboarding steps for new employees?"}'

# 8. Test with IT guidelines question
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the password requirements?"}'
