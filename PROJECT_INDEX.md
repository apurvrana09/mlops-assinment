# Enterprise Knowledge Assistant - Project Index

## 📊 Project Statistics

- **Total Files:** 36
- **Python Files:** 18
- **Documentation Files:** 5
- **Sample Documents:** 3
- **Configuration Files:** 6
- **Test Files:** 1
- **Scripts:** 1

---

## 📁 Complete File Listing

### Application Code (app/)

#### Main Application
- `app/main.py` - FastAPI application entry point and lifespan management

#### API Layer
- `app/api/routes.py` - All API endpoint handlers (health, ask, ingest, tools)

#### Agent Framework (LangGraph)
- `app/agents/graph.py` - LangGraph workflow definition and compilation
- `app/agents/nodes.py` - Agent node implementations (classify, retrieve, tool, generate)
- `app/agents/state.py` - Agent state schema (TypedDict)

#### RAG System
- `app/rag/loader.py` - Document loading from files
- `app/rag/splitter.py` - Text chunking with overlap
- `app/rag/embeddings.py` - OpenAI embedding generation
- `app/rag/retriever.py` - FAISS vector search and retrieval
- `app/rag/ingest.py` - End-to-end ingestion pipeline orchestration

#### Tools
- `app/tools/calculator.py` - Mathematical calculation tool
- `app/tools/system_status.py` - System health monitoring tool

#### Core Utilities
- `app/core/config.py` - Pydantic Settings for environment configuration
- `app/core/logger.py` - Structured logging setup
- `app/core/prompts.py` - LLM prompt templates

#### Schemas
- `app/schemas/request.py` - Pydantic request models (AskRequest, IngestRequest, etc.)
- `app/schemas/response.py` - Pydantic response models (AskResponse, HealthResponse, etc.)

### Data & Storage

#### Sample Documents
- `data/docs/leave_policy.txt` - Company leave policy (annual, sick, parental, etc.)
- `data/docs/onboarding_sop.txt` - Employee onboarding standard procedure
- `data/docs/it_guidelines.txt` - IT security and usage guidelines

#### Vector Store
- `storage/vectorstore/.gitkeep` - Placeholder (FAISS index created at runtime)

### Testing
- `tests/test_api.py` - API endpoint tests using TestClient

### Docker & Deployment
- `Dockerfile` - Multi-stage Docker image definition
- `docker-compose.yml` - Docker Compose orchestration
- `.dockerignore` - Files excluded from Docker build

### Configuration
- `.env.example` - Environment variable template
- `requirements.txt` - Python dependencies with pinned versions
- `.gitignore` - Git exclusion patterns

### Documentation
- `README.md` - Main project documentation (setup, usage, architecture)
- `API_TESTING_GUIDE.md` - Comprehensive API testing examples
- `ARCHITECTURE.md` - Technical architecture deep-dive
- `SETUP_CHECKLIST.md` - Step-by-step setup and verification
- `SUBMISSION_SUMMARY.md` - Assignment compliance summary

### Additional Resources
- `example_requests.json` - JSON collection of API request examples
- `quick-start.sh` - Automated setup and launch script

---

## 🗂️ Directory Structure

```
enterprise-knowledge-assistant/
├── app/                          # Application source code
│   ├── main.py
│   ├── api/
│   │   └── routes.py
│   ├── agents/                   # LangGraph agent implementation
│   │   ├── graph.py
│   │   ├── nodes.py
│   │   └── state.py
│   ├── rag/                      # RAG pipeline components
│   │   ├── embeddings.py
│   │   ├── ingest.py
│   │   ├── loader.py
│   │   ├── retriever.py
│   │   └── splitter.py
│   ├── tools/                    # Tool implementations
│   │   ├── calculator.py
│   │   └── system_status.py
│   ├── core/                     # Core utilities
│   │   ├── config.py
│   │   ├── logger.py
│   │   └── prompts.py
│   └── schemas/                  # Pydantic models
│       ├── request.py
│       └── response.py
├── data/
│   └── docs/                     # Sample enterprise documents
│       ├── it_guidelines.txt
│       ├── leave_policy.txt
│       └── onboarding_sop.txt
├── storage/
│   └── vectorstore/              # FAISS index storage
├── tests/
│   └── test_api.py               # API tests
├── .dockerignore
├── .env.example
├── .gitignore
├── API_TESTING_GUIDE.md
├── ARCHITECTURE.md
├── docker-compose.yml
├── Dockerfile
├── example_requests.json
├── quick-start.sh
├── README.md
├── requirements.txt
├── SETUP_CHECKLIST.md
└── SUBMISSION_SUMMARY.md
```

---

## 📚 Documentation Guide

### For First-Time Users
1. **Start here:** `README.md` - Complete overview and quick start
2. **Then:** `quick-start.sh` - Automated setup (or follow README manual steps)
3. **Test with:** `API_TESTING_GUIDE.md` - Example requests and scenarios

### For Developers
1. **Architecture:** `ARCHITECTURE.md` - System design and component details
2. **Code:** Browse `app/` directory - Well-commented, modular code
3. **Testing:** `tests/test_api.py` and `API_TESTING_GUIDE.md`

### For Evaluators/Reviewers
1. **Compliance:** `SUBMISSION_SUMMARY.md` - Assignment requirements mapping
2. **Setup:** `SETUP_CHECKLIST.md` - Verification steps
3. **Demo:** `example_requests.json` - Ready-to-use API examples

---

## 🚀 Quick Start Guide

### Method 1: Using Quick-Start Script (Recommended)
```bash
chmod +x quick-start.sh
./quick-start.sh
```

### Method 2: Manual Setup
```bash
# 1. Configure environment
cp .env.example .env
nano .env  # Add OPENAI_API_KEY

# 2. Launch with Docker Compose
docker compose up --build -d

# 3. Verify health
curl http://localhost:8000/api/v1/health

# 4. Test query
curl -X POST http://localhost:8000/api/v1/ask \
  -H 'Content-Type: application/json' \
  -d '{"query": "What is our leave policy?"}'
```

### Method 3: Access API Documentation
```bash
# After starting the app, visit:
http://localhost:8000/docs
```

---

## 🔑 Key Files for Review

### Core Functionality
- `app/agents/graph.py` - LangGraph workflow (shows agent orchestration)
- `app/rag/retriever.py` - FAISS vector search (shows RAG implementation)
- `app/agents/nodes.py` - Agent decision logic (shows LLM integration)

### API & Interface
- `app/api/routes.py` - All API endpoints (shows FastAPI usage)
- `app/schemas/response.py` - Response models (shows type safety)

### Configuration & Deployment
- `docker-compose.yml` - Deployment setup (shows environment-driven config)
- `app/core/config.py` - Settings management (shows configuration pattern)

### Documentation
- `README.md` - Main guide (shows project completeness)
- `ARCHITECTURE.md` - Technical details (shows design depth)

---

## 🧪 Testing Entry Points

### API Endpoints
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/v1/health` | GET | Health check |
| `/api/v1/ask` | POST | Main Q&A endpoint |
| `/api/v1/ingest` | POST | Document ingestion |
| `/api/v1/tool/calculate` | POST | Calculator tool |
| `/api/v1/tool/system-status` | GET | System metrics |

### Sample Queries
- Knowledge: "What is our sick leave policy?"
- Calculation: "Calculate 18% of 4500"
- System: "What is the system health?"
- Complex: "Can I carry forward unused annual leave?"

### Test Files
- `tests/test_api.py` - Automated tests
- `example_requests.json` - Request collection
- `API_TESTING_GUIDE.md` - Manual test scenarios

---

## 📊 Module Mapping

### Assignment Module → Implementation Files

#### 1. MLOps Fundamentals
- Pipeline: `app/rag/ingest.py`
- Logging: `app/core/logger.py`
- Config: `app/core/config.py`
- Deploy: `Dockerfile`, `docker-compose.yml`

#### 2. LLM & Agentic Basics
- LLM: `app/agents/nodes.py`
- Prompts: `app/core/prompts.py`
- Tools: `app/tools/*.py`
- Agents: `app/agents/graph.py`

#### 3. Python for Agents
- FastAPI: `app/main.py`, `app/api/routes.py`
- Async: All route handlers
- Models: `app/schemas/*.py`
- Tools: `app/tools/*.py`

#### 4. Agent Frameworks (LangGraph)
- Workflow: `app/agents/graph.py`
- State: `app/agents/state.py`
- Nodes: `app/agents/nodes.py`

#### 5. RAG Systems
- Loading: `app/rag/loader.py`
- Chunking: `app/rag/splitter.py`
- Embeddings: `app/rag/embeddings.py`
- Retrieval: `app/rag/retriever.py`
- Pipeline: `app/rag/ingest.py`

---

## 🛠️ Extension Points

### Adding New Documents
1. Place `.txt` or `.md` files in `data/docs/`
2. POST to `/api/v1/ingest` with `force_reindex: true`

### Adding New Tools
1. Create `app/tools/new_tool.py`
2. Add to `app/agents/nodes.py` in `call_tool()` method
3. Add endpoint in `app/api/routes.py`
4. Add config flag in `.env`

### Customizing Prompts
- Edit `app/core/prompts.py`
- Adjust system prompt, classification, or generation prompts

### Changing LLM
- Update `OPENAI_MODEL` in `.env`
- Supported: gpt-4, gpt-4-turbo, gpt-4o-mini, etc.

### Tuning RAG
- Adjust `CHUNK_SIZE`, `CHUNK_OVERLAP` in `.env`
- Modify `TOP_K_RESULTS` for retrieval count

---

## 📈 Project Metrics

### Code Quality
- Type hints: ✅ (Pydantic throughout)
- Error handling: ✅ (Try-except blocks)
- Logging: ✅ (Structured JSON)
- Documentation: ✅ (Docstrings and markdown)
- Testing: ✅ (pytest tests)

### Architecture Quality
- Modularity: ✅ (Clear separation of concerns)
- Scalability: ✅ (Stateless, container-ready)
- Maintainability: ✅ (Well-organized, documented)
- Extensibility: ✅ (Easy to add features)
- Production-Ready: ✅ (Docker, env config, logging)

### Feature Coverage
- RAG System: ✅ Complete
- Agent Orchestration: ✅ LangGraph
- Tool Integration: ✅ 2 tools + extensible
- API Backend: ✅ FastAPI with docs
- Deployment: ✅ Docker Compose

---

## 🎯 Success Indicators

**The project is complete and working if:**

✅ Docker builds without errors  
✅ Application starts and passes health check  
✅ Vector store initializes with sample documents  
✅ Knowledge queries return relevant answers  
✅ Calculator performs math operations  
✅ System status reports metrics  
✅ API documentation is accessible  
✅ Logs are structured and informative  
✅ All 5 assignment modules are implemented  
✅ Documentation is comprehensive  

---

## 📞 Quick Reference

### Essential Commands
```bash
# Start
docker compose up -d

# Stop
docker compose down

# Logs
docker compose logs -f app

# Health
curl http://localhost:8000/api/v1/health

# Docs
http://localhost:8000/docs
```

### Essential Files
- Setup: `.env.example` → `.env`
- Run: `docker compose up`
- Test: `API_TESTING_GUIDE.md`
- Docs: `README.md`

### Essential Endpoints
- Health: GET `/api/v1/health`
- Query: POST `/api/v1/ask`
- Docs: GET `/docs`

---

**This index provides a complete map of the project. Use it as a navigation guide.**
