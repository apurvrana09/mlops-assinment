# Architecture & Deployment Guide

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client Layer                             │
│  (curl, Postman, Web UI, Mobile App, Other Services)            │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                           │
│                     FastAPI Application                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   /health    │  │    /ask      │  │   /ingest    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Orchestration Layer                            │
│                   LangGraph Agent Workflow                       │
│                                                                   │
│  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐     │
│  │Classify │───▶│Retrieve │───▶│  Call   │───▶│Generate │     │
│  │ Intent  │    │ Context │    │  Tool   │    │ Answer  │     │
│  └─────────┘    └─────────┘    └─────────┘    └─────────┘     │
└────────────────────────┬───────────────┬───────────────┬────────┘
                         │               │               │
        ┌────────────────┘               │               └────────────┐
        ▼                                ▼                            ▼
┌──────────────┐              ┌──────────────────┐       ┌──────────────┐
│  RAG Layer   │              │   Tool Layer     │       │  LLM Layer   │
│              │              │                  │       │              │
│ ┌──────────┐ │              │ ┌──────────────┐│       │ ┌──────────┐ │
│ │ Document │ │              │ │  Calculator  ││       │ │  OpenAI  │ │
│ │  Loader  │ │              │ └──────────────┘│       │ │   GPT    │ │
│ └──────────┘ │              │ ┌──────────────┐│       │ └──────────┘ │
│ ┌──────────┐ │              │ │    System    ││       │              │
│ │   Text   │ │              │ │    Status    ││       └──────────────┘
│ │ Splitter │ │              │ └──────────────┘│
│ └──────────┘ │              └──────────────────┘
│ ┌──────────┐ │
│ │Embedding │ │
│ │Generator │ │
│ └──────────┘ │
│ ┌──────────┐ │
│ │  FAISS   │ │
│ │Retriever │ │
│ └──────────┘ │
└──────────────┘
        │
        ▼
┌──────────────┐
│ Storage Layer│
│              │
│ Vector Store │
│  (FAISS)     │
└──────────────┘
```

### Data Flow Architecture

#### 1. Ingestion Pipeline (Data Flow)

```
Document Files (*.txt, *.md)
    ↓
DocumentLoader.load_documents()
    ↓
[{"content": "...", "metadata": {...}}]
    ↓
TextSplitter.split_documents()
    ↓
[Chunks with metadata]
    ↓
EmbeddingGenerator.generate_embeddings()
    ↓
[Embedding Vectors (1536-dim)]
    ↓
FAISS Index Creation
    ↓
Index Persistence (disk)
```

#### 2. Inference Pipeline (Query Flow)

```
User Query
    ↓
FastAPI Endpoint
    ↓
LangGraph Workflow Execution
    │
    ├─→ Intent Classification
    │   └─→ OpenAI API Call
    │
    ├─→ Context Retrieval (if KNOWLEDGE_RETRIEVAL)
    │   ├─→ Generate Query Embedding
    │   ├─→ FAISS Similarity Search
    │   └─→ Top-K Results
    │
    ├─→ Tool Call (if CALCULATION or SYSTEM_STATUS)
    │   ├─→ Calculator.calculate()
    │   └─→ SystemStatus.get_status()
    │
    └─→ Answer Generation
        ├─→ Construct Prompt (context + tool results)
        ├─→ OpenAI API Call
        └─→ Final Answer
    ↓
Structured JSON Response
```

## Technology Stack

### Core Framework Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Web Framework** | FastAPI | 0.115.0 | Async REST API |
| **ASGI Server** | Uvicorn | 0.30.6 | Production server |
| **Validation** | Pydantic | 2.9.0 | Data validation |
| **Agent Framework** | LangGraph | 0.2.34 | Workflow orchestration |
| **LLM Integration** | OpenAI SDK | 1.51.0 | LLM API calls |
| **Vector DB** | FAISS | 1.8.0 | Similarity search |
| **Embeddings** | OpenAI | text-embedding-3-small | 1536-dim vectors |

### Infrastructure Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Containerization** | Docker | Application packaging |
| **Orchestration** | Docker Compose | Local deployment |
| **Base Image** | Python 3.11-slim | Runtime environment |
| **Process Manager** | Uvicorn | ASGI process management |

## Component Details

### 1. FastAPI Application Layer

**Responsibilities:**
- HTTP request handling
- Request validation (Pydantic)
- Response formatting
- CORS management
- Error handling
- API documentation (OpenAPI/Swagger)

**Key Files:**
- `app/main.py`: Application entry point
- `app/api/routes.py`: Route handlers
- `app/schemas/`: Request/response models

**Configuration:**
- Port: 8000 (configurable)
- CORS: Configurable origins
- Timeout: 120s default
- Documentation: `/docs`, `/redoc`

### 2. LangGraph Orchestration Layer

**Responsibilities:**
- Agent workflow definition
- State management
- Node execution
- Conditional routing
- Error propagation

**Workflow Nodes:**
1. **classify_intent**: Determines user intent using LLM
2. **retrieve_context**: Performs RAG retrieval if needed
3. **call_tool**: Executes tools based on intent
4. **generate_answer**: Creates final response using LLM

**State Schema:**
```python
{
    "query": str,
    "intent": Optional[str],
    "retrieved_context": Optional[List[Dict]],
    "context_text": Optional[str],
    "tool_name": Optional[str],
    "tool_result": Optional[Dict],
    "answer": str,
    "include_sources": bool,
    "error": Optional[str]
}
```

### 3. RAG System Layer

**Components:**

**DocumentLoader:**
- Loads .txt and .md files
- Extracts metadata
- Error handling

**TextSplitter:**
- Recursive character-based splitting
- Configurable chunk size (default: 1000 chars)
- Configurable overlap (default: 200 chars)
- Smart boundary detection (sentences, words)

**EmbeddingGenerator:**
- OpenAI text-embedding-3-small
- Batch processing
- 1536-dimensional vectors

**VectorRetriever:**
- FAISS IndexFlatL2 (L2 distance)
- Top-K retrieval (default: K=3)
- Index persistence
- Lazy loading

**Pipeline:**
- Orchestrates: Load → Split → Embed → Index
- One-time ingestion
- Reindexing on demand

### 4. Tool Layer

**Calculator Tool:**
- Expression evaluation
- Percentage calculations ("18% of 4500")
- Basic arithmetic (+, -, *, /, %, parentheses)
- Safe expression parsing

**System Status Tool:**
- CPU usage monitoring
- Memory metrics
- Disk space tracking
- Process information
- Vector store health check
- Overall status determination

**Extension Pattern:**
```python
class NewTool:
    @staticmethod
    def execute(params) -> dict:
        # Tool logic
        return {"success": True, "result": "..."}
```

### 5. LLM Integration Layer

**Primary LLM:**
- Model: gpt-4o-mini (configurable)
- Temperature: 0.7 (configurable)
- Max tokens: 1000 (configurable)

**Embedding Model:**
- Model: text-embedding-3-small
- Dimensions: 1536
- Cost-effective for high-volume embedding

**Prompt Templates:**
- System prompt: Role definition
- Classification prompt: Intent detection
- RAG prompt: Context-based answering
- Generation prompt: Multi-source synthesis

## Configuration Management

### Environment-Driven Architecture

**Configuration Hierarchy:**
1. Environment variables (.env)
2. Pydantic Settings validation
3. Default values (fallback)

**Configuration Module:**
```python
# app/core/config.py
class Settings(BaseSettings):
    # All settings loaded from environment
    # Validation on startup
    # Type safety with Pydantic
```

**Benefits:**
- No hardcoded values
- Environment-specific configs (dev/staging/prod)
- Easy secret rotation
- Container-friendly
- 12-factor app compliance

## Logging Architecture

### Structured Logging

**Format:**
```json
{
  "time": "ISO-8601 timestamp",
  "level": "INFO|WARNING|ERROR",
  "module": "module.name",
  "message": "Log message"
}
```

**Log Levels:**
- DEBUG: Detailed diagnostic information
- INFO: General informational messages
- WARNING: Warning messages
- ERROR: Error messages
- CRITICAL: Critical errors

**Key Logging Points:**
1. Request received (API layer)
2. Intent classified (Agent layer)
3. Context retrieved (RAG layer)
4. Tool called (Tool layer)
5. Answer generated (LLM layer)
6. Response sent (API layer)

## Deployment Architecture

### Docker Deployment

**Container Specifications:**
- Base Image: python:3.11-slim
- Working Directory: /app
- Exposed Port: 8000
- Health Check: /api/v1/health (30s interval)

**Volume Mounts:**
1. `./storage/vectorstore:/app/storage/vectorstore` (Index persistence)
2. `./data/docs:/app/data/docs` (Document access)

**Environment Variables:**
- Passed via docker-compose or --env-file
- Validated on startup
- Fail-fast on missing required vars

### Production Considerations

**Scaling Strategy:**

**Horizontal Scaling:**
- Deploy multiple container replicas
- Load balancer in front (nginx, ALB)
- Shared vector store (S3, EFS, NFS)
- Stateless design enables scaling

**Vertical Scaling:**
- Increase container resources
- Tune worker count (Uvicorn)
- Optimize batch sizes

**High Availability:**

```
Load Balancer (nginx)
    ├─→ Container 1 (8000)
    ├─→ Container 2 (8001)
    └─→ Container 3 (8002)
         │
         ├─→ Shared Vector Store (EFS)
         └─→ OpenAI API
```

**Monitoring Stack:**

```
Application
    ↓ (metrics)
Prometheus
    ↓ (visualization)
Grafana
    ↓ (alerts)
AlertManager
```

**Key Metrics:**
- Request rate
- Response time (p50, p95, p99)
- Error rate
- LLM API latency
- Vector search latency
- Memory usage
- CPU usage
- Cache hit rate

## Security Architecture

### Security Layers

**1. API Security:**
- CORS configuration
- Input validation (Pydantic)
- Request size limits
- Rate limiting (recommended: add middleware)

**2. Secret Management:**
- Environment variables only
- Never commit .env to git
- Secret rotation support
- No secrets in logs

**3. Data Security:**
- Sanitize user inputs
- Safe expression evaluation
- No SQL injection risk (no SQL)
- File path validation

**4. Network Security:**
- HTTPS in production (reverse proxy)
- Internal network for containers
- Firewall rules
- VPN for sensitive deployments

## Performance Optimization

### Current Optimizations

1. **Embedding Caching**: Generated once during ingestion
2. **Index Persistence**: Avoid re-embedding on restart
3. **Async Endpoints**: Non-blocking I/O
4. **Batch Embeddings**: Multiple texts in one API call
5. **FAISS L2**: Optimized similarity search

### Future Optimizations

1. **Response Caching**: Cache common queries
2. **Embedding Cache**: Redis for embedding lookups
3. **Connection Pooling**: HTTP connection reuse
4. **Model Quantization**: Smaller model variants
5. **CDN**: Static asset delivery
6. **Database**: PostgreSQL for persistent data

## Troubleshooting Guide

### Common Issues

**Issue: Application won't start**
- Check: OPENAI_API_KEY in .env
- Check: Docker daemon running
- Check: Port 8000 not in use
- Check: Docker logs for errors

**Issue: Vector store not initialized**
- Solution: Call /api/v1/ingest with force_reindex=true
- Check: data/docs contains files
- Check: Storage directory writable

**Issue: Slow responses**
- Check: OpenAI API status
- Check: System resources (CPU, memory)
- Check: Network latency
- Optimize: Reduce TOP_K_RESULTS

**Issue: Incorrect answers**
- Check: Document quality
- Check: Chunk size (may be too large/small)
- Check: Retrieval top_k (may need more context)
- Check: LLM temperature (reduce for consistency)

## Extension Guide

### Adding a New Tool

1. **Create tool module** (`app/tools/new_tool.py`):
```python
class NewTool:
    @staticmethod
    def execute(params) -> dict:
        return {"success": True, "result": "..."}

new_tool = NewTool()
```

2. **Add configuration** (`.env`):
```bash
ENABLE_TOOL_NEW_TOOL=true
```

3. **Update agent nodes** (`app/agents/nodes.py`):
```python
elif intent == "NEW_INTENT" and settings.ENABLE_TOOL_NEW_TOOL:
    result = new_tool.execute(query)
    state["tool_name"] = "new_tool"
    state["tool_result"] = result
```

4. **Add API endpoint** (`app/api/routes.py`):
```python
@router.post("/tool/new-tool")
async def call_new_tool(request: NewToolRequest):
    return new_tool.execute(request.params)
```

### Adding Document Formats

1. **Update loader** (`app/rag/loader.py`):
```python
supported_extensions = ['.txt', '.md', '.pdf', '.docx']

def _load_pdf(self, file_path):
    # PDF parsing logic
    return {"content": text, "metadata": {...}}
```

2. **Install dependencies**:
```bash
# requirements.txt
pypdf2==3.0.0
python-docx==1.0.0
```

## Deployment Checklist

### Pre-Deployment

- [ ] Environment variables configured
- [ ] OpenAI API key valid and funded
- [ ] Documents added to data/docs
- [ ] Vector store initialized
- [ ] Health check passing
- [ ] All tests passing

### Production Deployment

- [ ] Use production OpenAI API key
- [ ] Set APP_ENV=production
- [ ] Configure proper CORS_ORIGINS
- [ ] Set up HTTPS/TLS (reverse proxy)
- [ ] Enable rate limiting
- [ ] Set up monitoring (Prometheus)
- [ ] Configure log aggregation
- [ ] Set up alerts
- [ ] Document runbook
- [ ] Backup strategy for vector store

### Post-Deployment

- [ ] Verify health endpoint
- [ ] Test all API endpoints
- [ ] Monitor logs for errors
- [ ] Check resource utilization
- [ ] Validate responses
- [ ] Review metrics
- [ ] Test disaster recovery

---

**This architecture is designed for:**
- ✅ Easy local development
- ✅ Smooth production deployment
- ✅ Horizontal scalability
- ✅ Observability
- ✅ Maintainability
- ✅ Extensibility
