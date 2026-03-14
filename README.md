# Enterprise Knowledge Assistant

> **AI-Powered Knowledge Management with RAG and Agentic Workflows**

A production-ready MLOps prototype demonstrating enterprise knowledge management using Retrieval-Augmented Generation (RAG), LLM agents, and tool orchestration. Built with FastAPI, LangGraph, and FAISS.

---

## 🎯 Project Overview

This application is a comprehensive MLOps prototype that combines multiple AI/ML engineering concepts into a single, runnable system:

- **RAG System**: Semantic search over enterprise documents using vector embeddings
- **Agentic Workflows**: LangGraph-based agent orchestration for intelligent decision-making
- **Tool Integration**: Extensible tool calling framework (calculator, system monitoring)
- **Production Architecture**: Environment-driven, containerized, API-first design
- **MLOps Lifecycle**: Complete pipeline from data ingestion to inference

### Key Features

✅ Natural language question answering over company documents  
✅ Intelligent intent classification and routing  
✅ Vector similarity search with FAISS  
✅ Multi-step reasoning with LangGraph  
✅ Extensible tool calling framework  
✅ Fully containerized with Docker  
✅ Environment-variable driven configuration  
✅ Structured logging and monitoring hooks  
✅ RESTful API with FastAPI  
✅ Async Python implementation  

---

## 🏗️ Architecture

```
User Query
    ↓
FastAPI Endpoint (/api/v1/ask)
    ↓
LangGraph Agent Workflow
    ├─→ Classify Intent
    ├─→ Retrieve Context (RAG)
    ├─→ Call Tools (if needed)
    └─→ Generate Answer (LLM)
    ↓
Structured JSON Response
```

### MLOps Lifecycle Mapping

1. **Data Ingestion**: Document loading and preprocessing
2. **Feature Engineering**: Text chunking and embedding generation
3. **Model Storage**: Vector index persistence (FAISS)
4. **Inference Pipeline**: Query → Retrieval → Generation
5. **Monitoring**: Structured logs and health checks
6. **Deployment**: Containerized, environment-driven

---

## 📁 Project Structure

```
enterprise-knowledge-assistant/
├── app/
│   ├── main.py                    # FastAPI application entry
│   ├── api/
│   │   └── routes.py              # API endpoints
│   ├── agents/
│   │   ├── graph.py               # LangGraph workflow
│   │   ├── nodes.py               # Agent node implementations
│   │   └── state.py               # Agent state schema
│   ├── rag/
│   │   ├── loader.py              # Document loading
│   │   ├── splitter.py            # Text chunking
│   │   ├── embeddings.py          # OpenAI embeddings
│   │   ├── retriever.py           # FAISS vector search
│   │   └── ingest.py              # Ingestion pipeline
│   ├── tools/
│   │   ├── calculator.py          # Math calculator tool
│   │   └── system_status.py       # System monitoring tool
│   ├── core/
│   │   ├── config.py              # Configuration management
│   │   ├── logger.py              # Structured logging
│   │   └── prompts.py             # LLM prompt templates
│   └── schemas/
│       ├── request.py             # Pydantic request models
│       └── response.py            # Pydantic response models
├── data/
│   └── docs/                      # Sample enterprise documents
│       ├── leave_policy.txt
│       ├── onboarding_sop.txt
│       └── it_guidelines.txt
├── storage/
│   └── vectorstore/               # FAISS index persistence
├── tests/
│   └── test_api.py                # API tests
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .dockerignore
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose installed
- OpenAI API key (or compatible LLM API)

### Setup Instructions

**1. Clone and Navigate**

```bash
cd /home/apurvr/Documents/H2/mlops-assinment
```

**2. Configure Environment**

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```bash
OPENAI_API_KEY=sk-your-actual-api-key-here
```

**3. Run with Docker Compose**

```bash
docker compose up --build
```

The application will:
- Build the Docker image
- Start the FastAPI server on port 8000
- Automatically ingest sample documents
- Create vector embeddings
- Initialize FAISS index

**4. Access the Application**

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/v1/health
- **Root Endpoint**: http://localhost:8000

---

## 🧪 Testing the Application

### Example API Requests

**1. Health Check**

```bash
curl http://localhost:8000/api/v1/health
```

**2. Knowledge Question (RAG)**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is our sick leave policy?",
    "include_sources": true
  }'
```

**3. Tool Call - Calculator**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Calculate 18% of 4500"
  }'
```

**4. Tool Call - System Status**

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the system status?"
  }'
```

**5. Direct Tool Access - Calculator**

```bash
curl -X POST http://localhost:8000/api/v1/tool/calculate \
  -H "Content-Type: application/json" \
  -d '{
    "expression": "25% of 1200"
  }'
```

**6. Direct Tool Access - System Status**

```bash
curl http://localhost:8000/api/v1/tool/system-status
```

**7. Document Ingestion (Force Reindex)**

```bash
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "force_reindex": true
  }'
```

### Sample User Queries

Test these queries via the `/api/v1/ask` endpoint:

1. **"What is our annual leave policy?"**
   - Intent: KNOWLEDGE_RETRIEVAL
   - Uses RAG to retrieve from leave_policy.txt

2. **"How many sick days do employees get?"**
   - Intent: KNOWLEDGE_RETRIEVAL
   - Retrieves specific information from documents

3. **"Calculate GST at 18% on 4500 rupees"**
   - Intent: CALCULATION
   - Calls calculator tool

4. **"What are the password requirements?"**
   - Intent: KNOWLEDGE_RETRIEVAL
   - Retrieves from IT guidelines

5. **"Check system health"**
   - Intent: SYSTEM_STATUS
   - Calls system status tool

---

## 🛠️ Configuration

All configuration is managed via environment variables in `.env`:

### Required Variables

```bash
OPENAI_API_KEY=your-api-key-here  # REQUIRED
```

### Application Settings

```bash
APP_NAME=Enterprise Knowledge Assistant
APP_ENV=development
APP_HOST=0.0.0.0
APP_PORT=8000
LOG_LEVEL=INFO
```

### LLM Configuration

```bash
OPENAI_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
LLM_TEMPERATURE=0.7
LLM_MAX_TOKENS=1000
```

### RAG Configuration

```bash
VECTOR_DB_PATH=./storage/vectorstore
DATA_DIR=./data/docs
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=3
```

### Tool Configuration

```bash
ENABLE_TOOL_CALCULATOR=true
ENABLE_TOOL_SYSTEM_STATUS=true
```

---

## 📊 Module Implementation Mapping

### 1. MLOps Fundamentals

**Implemented through:**
- **Lifecycle Management**: Clear data ingestion → preprocessing → embedding → retrieval → inference pipeline
- **Experiment Tracking**: Structured logging at each pipeline stage
- **Model Storage**: FAISS index persistence and versioning
- **Deployment**: Containerized, environment-driven architecture
- **Monitoring**: Health checks, structured logs, system status tool

**Files**: `app/rag/ingest.py`, `app/core/config.py`, `app/core/logger.py`, `Dockerfile`

### 2. LLM & Agentic Basics

**Implemented through:**
- **LLM Integration**: OpenAI GPT models for generation
- **Prompt Engineering**: Structured prompts in `app/core/prompts.py`
- **Agent Decision-Making**: Intent classification and routing
- **Tool Calling**: Dynamic tool selection based on intent
- **Multi-Step Tasks**: LangGraph orchestration

**Files**: `app/agents/nodes.py`, `app/core/prompts.py`, `app/agents/graph.py`

### 3. Python for Agents

**Implemented through:**
- **FastAPI Backend**: RESTful API with async endpoints
- **Pydantic Models**: Type-safe request/response schemas
- **Async Python**: Async endpoint handlers
- **Tool Endpoints**: Reusable backend APIs for tools
- **Error Handling**: Comprehensive exception handling

**Files**: `app/main.py`, `app/api/routes.py`, `app/schemas/*.py`

### 4. Agent Frameworks (LangGraph)

**Implemented through:**
- **State Graph**: LangGraph StateGraph for workflow orchestration
- **Node Functions**: Modular node implementations
- **State Management**: TypedDict-based state passing
- **Conditional Routing**: Intent-based decision making
- **Pipeline Composition**: Sequential and parallel execution

**Files**: `app/agents/graph.py`, `app/agents/nodes.py`, `app/agents/state.py`

### 5. RAG Systems

**Implemented through:**
- **Document Loading**: Multi-format document ingestion
- **Text Chunking**: Recursive character-based splitting with overlap
- **Embeddings**: OpenAI text-embedding-3-small
- **Vector Store**: FAISS for efficient similarity search
- **Retrieval**: Top-k semantic search
- **Context Augmentation**: Retrieved context injected into prompts

**Files**: `app/rag/*.py` (loader, splitter, embeddings, retriever, ingest)

---

## 🐳 Docker Usage

### Using Docker Compose (Recommended)

```bash
# Build and start
docker compose up --build

# Run in background
docker compose up -d

# View logs
docker compose logs -f

# Stop
docker compose down

# Stop and remove volumes
docker compose down -v
```

### Using Docker Directly

```bash
# Build image
docker build -t enterprise-knowledge-assistant .

# Run container
docker run -p 8000:8000 \
  --env-file .env \
  -v $(pwd)/storage/vectorstore:/app/storage/vectorstore \
  -v $(pwd)/data/docs:/app/data/docs \
  enterprise-knowledge-assistant
```

---

## 🧩 Adding Custom Documents

1. Add `.txt` or `.md` files to `data/docs/`
2. Trigger reindexing:

```bash
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"force_reindex": true}'
```

3. Query your new documents via `/api/v1/ask`

---

## 🔍 Monitoring and Observability

### Structured Logs

All operations generate structured JSON logs:

```json
{
  "time": "2026-03-13 10:30:00",
  "level": "INFO",
  "module": "app.agents.nodes",
  "message": "Classified intent: KNOWLEDGE_RETRIEVAL"
}
```

### Health Checks

```bash
# Application health
curl http://localhost:8000/api/v1/health

# System metrics
curl http://localhost:8000/api/v1/tool/system-status
```

---

## 🧪 Running Tests

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

---

## 🔧 Development Setup (Without Docker)

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your API key

# Run application
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 📈 Performance Considerations

- **Embedding Caching**: Embeddings are generated once during ingestion
- **Index Persistence**: FAISS index is saved to disk and reloaded on startup
- **Async Operations**: FastAPI endpoints use async/await for concurrency
- **Chunking Strategy**: 1000 char chunks with 200 char overlap balances context and speed
- **Top-K Retrieval**: Default k=3 for fast retrieval with good coverage

---

## 🔐 Security Best Practices

✅ **Secrets Management**: All sensitive values in environment variables  
✅ **API Key Validation**: Application fails fast if OPENAI_API_KEY missing  
✅ **Input Validation**: Pydantic schemas validate all requests  
✅ **CORS Configuration**: Configurable via CORS_ORIGINS env var  
✅ **Expression Safety**: Calculator validates expressions before evaluation  

---

## 🚦 Troubleshooting

### Application won't start

```bash
# Check Docker logs
docker compose logs app

# Verify .env file exists and contains OPENAI_API_KEY
cat .env | grep OPENAI_API_KEY
```

### Vector store not initialized

```bash
# Force reindexing
curl -X POST http://localhost:8000/api/v1/ingest \
  -H "Content-Type: application/json" \
  -d '{"force_reindex": true}'
```

### Port 8000 already in use

```bash
# Change port in .env
APP_PORT=8001

# Rebuild
docker compose up --build
```

---

## 🎓 Assignment Module Coverage

| Module | Implementation | Evidence |
|--------|---------------|----------|
| **MLOps Fundamentals** | Complete data pipeline, logging, config management, containerization | `app/rag/`, `Dockerfile`, `app/core/` |
| **LLM & Agentic Basics** | Intent classification, tool calling, multi-step reasoning | `app/agents/nodes.py`, `app/core/prompts.py` |
| **Python for Agents** | FastAPI backend, async endpoints, Pydantic models | `app/main.py`, `app/api/routes.py` |
| **Agent Frameworks** | LangGraph orchestration, state management, workflow | `app/agents/graph.py` |
| **RAG Systems** | Document ingestion, embeddings, vector search, retrieval | `app/rag/` |

---

## 🚀 Future Enhancements

### Short Term
- [ ] Add more tools (web search, database queries)
- [ ] Implement conversation history
- [ ] Add user authentication
- [ ] Support more document formats (PDF, DOCX)
- [ ] Implement caching layer for embeddings

### Medium Term
- [ ] Add Prometheus metrics export
- [ ] Implement distributed tracing (OpenTelemetry)
- [ ] Multi-tenant support
- [ ] Fine-tuning pipeline for domain-specific models
- [ ] A/B testing framework for prompts

### Long Term
- [ ] Kubernetes deployment configurations
- [ ] CI/CD pipeline with automated testing
- [ ] Model performance monitoring dashboard
- [ ] Feedback loop for continuous improvement
- [ ] Multi-modal support (images, audio)

---

## 📝 License

This is a prototype application for educational and demonstration purposes.

---

## 👥 Support

For questions or issues:
- Check application logs: `docker compose logs -f`
- Review API documentation: http://localhost:8000/docs
- Verify environment configuration: `.env` file

---

## 🎯 Key Takeaways

This prototype demonstrates:

1. **Production-Ready MLOps**: Environment-driven config, containerization, structured logging
2. **Modern AI Architecture**: RAG + Agents + Tools working together
3. **Framework Mastery**: LangGraph for orchestration, FastAPI for APIs
4. **Best Practices**: Type safety, async Python, modular design
5. **Practical Application**: Solves real enterprise knowledge management problems

**Ready to run. Ready to extend. Ready to deploy.**

---

**Built with ❤️ using FastAPI, LangGraph, and FAISS**
