# RepoMind-AI

> **Graph-Grounded, Evidence-Verified (GGEV) GitHub Repository Intelligence Platform**

Paste any GitHub repository link to instantly receive:
- **Deterministic Tech Stack Analysis** (linked directly to manifest files).
- **Module & Dependency Flow Visualizations** (powered by Tree-sitter & React Flow).
- **Hierarchical Bottom-Up Summaries** (Function -> File -> Module -> System).
- **Hallucination-Guarded Code Q&A** with verifiable line-range citations.

---

## Architecture Overview

```
GitHub URL -> [Stage 0: Ingest] -> [Stage 1: Profiler] -> [Stage 2: Tree-sitter AST]
           -> [Stage 3: Graph] -> [Stage 4: PageRank/Clusters] -> [Stage 5: Hybrid Search]
           -> [Stage 6: Hierarchical Summary] -> [Stage 7: Diagrams]
           -> [Stage 8: Q&A Agent] -> [Stage 9: Grounding Verifier] -> Frontend UI
```

For full implementation instructions, consult [ROADMAP_AND_ARCHITECTURE.md](file:///c:/Users/Pranav/Desktop/Academics%20Semisters/projects/AI-Powered%20GitHub%20Repository%20Intelligence/Notes/ROADMAP_AND_ARCHITECTURE.md).

---

## Getting Started

### Prerequisites
- Docker & Docker Compose OR
- Python 3.11+ & Node.js 18+

### Quick Start with Docker
```bash
cp .env.example .env
docker-compose up --build
```
- Frontend UI: `http://localhost:3000`
- FastAPI Swagger Docs: `http://localhost:8000/docs`
