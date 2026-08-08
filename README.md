# 🤖 RAG Workflow - Intelligent Document Q&A System

A production-ready Retrieval-Augmented Generation (RAG) system built with LlamaIndex workflows, featuring local LLM integration (Ollama), HuggingFace embeddings, and streaming responses for intelligent document-based question answering.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![LlamaIndex](https://img.shields.io/badge/LlamaIndex-Latest-green.svg)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

### 🔍 Advanced RAG Pipeline
- **Workflow-Based Architecture**: Modular, event-driven design using LlamaIndex workflows
- **Three-Stage Process**: Ingest → Retrieve → Synthesize
- **Asynchronous Operations**: Non-blocking async/await throughout
- **Streaming Responses**: Real-time token-by-token output

### 🧠 Intelligent Retrieval
- **Vector Search**: Semantic similarity-based document retrieval
- **Top-K Retrieval**: Configurable number of relevant chunks (default: 2)
- **Context-Aware**: Maintains query context across workflow steps
- **Smart Indexing**: Efficient vector store indexing

### 💻 Local & Private
- **Ollama Integration**: Run LLMs locally (Llama 2, Mistral, etc.)
- **HuggingFace Embeddings**: High-quality BGE embeddings
- **No API Costs**: Everything runs on your machine
- **Data Privacy**: Your documents never leave your system

### 📚 Document Processing
- **Multiple Formats**: PDF, TXT, DOCX, MD, and more
- **Directory Ingestion**: Process entire folders at once
- **Automatic Chunking**: Smart document splitting
- **Metadata Preservation**: Maintains document context

### 🎯 Production Features
- **Error Handling**: Robust validation and error messages
- **Environment Config**: Secure token management via .env
- **Nested Event Loops**: Compatible with Jupyter notebooks
- **Verbose Logging**: Debug mode for troubleshooting

## 📋 Requirements

### System Requirements
- Python 3.8 or higher
- 8GB+ RAM (16GB recommended)
- Ollama installed and running
- HuggingFace account (free)

### Python Dependencies
```
llama-index>=0.9.0
llama-index-llms-ollama
llama-index-embeddings-huggingface
python-dotenv>=1.0.0
nest-asyncio>=1.5.0
```

### External Dependencies
- **Ollama**: Local LLM runtime
- **HuggingFace Token**: For embedding models

## 🔧 Installation

### 1. Install Ollama

#### macOS
```bash
brew install ollama
```

#### Linux
```bash
curl https://ollama.ai/install.sh | sh
```

#### Windows
Download from [ollama.ai](https://ollama.ai)

### 2. Pull LLM Model

```bash
# Start Ollama service
ollama serve

# In another terminal, pull a model
ollama pull llama2        # Default model (7B)
# OR
ollama pull mistral       # Alternative (7B)
ollama pull llama2:13b    # Larger model
ollama pull codellama     # Code-focused
```

### 3. Get HuggingFace Token

1. Visit [huggingface.co](https://huggingface.co)
2. Sign up for a free account
3. Go to Settings → Access Tokens
4. Create a new token (read permission is sufficient)
5. Copy the token (starts with `hf_...`)

### 4. Install Python Dependencies

```bash
pip install llama-index llama-index-llms-ollama llama-index-embeddings-huggingface python-dotenv nest-asyncio
```

Or use requirements.txt:
```bash
pip install -r requirements.txt
```

### 5. Configure Environment

Create a `.env` file in your project directory:
```env
HUGGINGFACE_TOKEN=hf_your_token_here
```

**Security Note**: Never commit your `.env` file!

Add to `.gitignore`:
```
.env
data/
__pycache__/
*.pyc
.vector_store/
```

### 6. Create Data Directory

```bash
mkdir data
```

Add your documents to the `data/` folder:
```
data/
├── document1.pdf
├── document2.txt
├── research_paper.pdf
└── notes.md
```

## 🚀 Usage

### Basic Usage

```bash
python rag.py
```

### Step-by-Step Example

```python
import asyncio
from rag import RAGWorkflow

async def main():
    # 1. Initialize the workflow
    workflow = RAGWorkflow(
        model_name="llama2",  # Ollama model
        embedding_model="BAAI/bge-small-en-v1.5"  # HuggingFace embedding
    )
    
    # 2. Ingest documents from directory
    print("📚 Ingesting documents...")
    await workflow.ingest_documents("data")
    print("✅ Documents indexed!")
    
    # 3. Ask questions
    print("\n🔍 Querying...")
    result = await workflow.query("What is the main topic discussed?")
    
    # 4. Stream the response
    print("💬 Response:")
    async for chunk in result.async_response_gen():
        print(chunk, end="", flush=True)
    print("\n")

if __name__ == "__main__":
    asyncio.run(main())
```

### Multiple Queries

```python
async def multi_query():
    workflow = RAGWorkflow()
    await workflow.ingest_documents("data")
    
    questions = [
        "What is RAG?",
        "How does retrieval work?",
        "What are the benefits?",
        "What are the limitations?"
    ]
    
    for question in questions:
        print(f"\n❓ Question: {question}")
        result = await workflow.query(question)
        print("💬 Answer: ", end="")
        async for chunk in result.async_response_gen():
            print(chunk, end="", flush=True)
        print("\n" + "="*60)

asyncio.run(multi_query())
```

### Interactive Mode

```python
async def interactive():
    workflow = RAGWorkflow()
    
    # Ingest documents once
    print("Loading documents...")
    await workflow.ingest_documents("data")
    print("Ready! Type 'exit' to quit.\n")
    
    # Interactive loop
    while True:
        question = input("You: ").strip()
        if question.lower() in ['exit', 'quit', 'q']:
            break
        
        if not question:
            continue
        
        result = await workflow.query(question)
        print("Assistant: ", end="")
        async for chunk in result.async_response_gen():
            print(chunk, end="", flush=True)
        print("\n")

asyncio.run(interactive())
```

## ⚙️ Configuration

### Change LLM Model

```python
# Use different Ollama model
workflow = RAGWorkflow(model_name="mistral")  # Mistral 7B
workflow = RAGWorkflow(model_name="llama2:13b")  # Larger Llama 2
workflow = RAGWorkflow(model_name="codellama")  # Code-focused
workflow = RAGWorkflow(model_name="phi")  # Microsoft Phi
```

**Available Models**: Check with `ollama list`

### Change Embedding Model

```python
# Different HuggingFace embeddings
workflow = RAGWorkflow(
    embedding_model="BAAI/bge-base-en-v1.5"  # Larger, more accurate
)

workflow = RAGWorkflow(
    embedding_model="sentence-transformers/all-MiniLM-L6-v2"  # Faster
)

workflow = RAGWorkflow(
    embedding_model="BAAI/bge-large-en-v1.5"  # Best quality
)
```

### Adjust Retrieval Settings

Modify the `retrieve` step:
```python
@step
async def retrieve(self, ctx: Context, ev: StartEvent) -> RetrieverEvent | None:
    # ... existing code ...
    
    # Retrieve more chunks for better context
    retriever = index.as_retriever(similarity_top_k=5)  # Changed from 2
    
    # ... rest of code ...
```

### Configure Response Synthesis

Modify the `synthesize` step:
```python
@step
async def synthesize(self, ctx: Context, ev: RetrieverEvent) -> StopEvent:
    # Use different synthesizer
    from llama_index.core.response_synthesizers import TreeSummarize
    
    summarizer = TreeSummarize(streaming=True, verbose=True)
    # ... rest of code ...
```

### Customize System Prompt

```python
from llama_index.core import PromptTemplate

# Define custom prompt
qa_prompt = PromptTemplate(
    "Context information is below.\n"
    "---------------------\n"
    "{context_str}\n"
    "---------------------\n"
    "Given the context above, answer the question: {query_str}\n"
    "Be concise and accurate. If you don't know, say so.\n"
)

# Apply to synthesizer
summarizer = CompactAndRefine(
    streaming=True,
    verbose=True,
    text_qa_template=qa_prompt
)
```

## 🏗️ Architecture

### Workflow Diagram

```
┌─────────────────────────────────────────────┐
│              RAGWorkflow                     │
└─────────────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
┌───────────────┐         ┌───────────────┐
│  1. INGEST    │         │  2. RETRIEVE  │
│   (Step)      │         │    (Step)     │
└───────┬───────┘         └───────┬───────┘
        │                         │
        ▼                         ▼
┌─────────────────────┐   ┌─────────────────┐
│ SimpleDirectoryReader│   │ VectorRetriever │
│ • Load documents    │   │ • Semantic search│
│ • Parse files       │   │ • Top-K results │
└─────────┬───────────┘   └────────┬────────┘
          │                        │
          ▼                        ▼
┌──────────────────────┐   ┌──────────────────┐
│  VectorStoreIndex    │   │  RetrieverEvent  │
│  • Create embeddings │   │  • Pass nodes    │
│  • Build index       │   │  • Store context │
└──────────────────────┘   └────────┬─────────┘
                                    │
                                    ▼
                            ┌───────────────┐
                            │ 3. SYNTHESIZE │
                            │    (Step)     │
                            └───────┬───────┘
                                    │
                                    ▼
                            ┌────────────────┐
                            │ CompactAndRefine│
                            │ • Combine nodes │
                            │ • Generate answer│
                            │ • Stream tokens │
                            └────────┬────────┘
                                     │
                                     ▼
                            ┌─────────────────┐
                            │   StopEvent     │
                            │  (Final Result) │
                            └─────────────────┘
```

### Data Flow

```
1. User Input
   ↓
2. StartEvent (query="...")
   ↓
3. Retrieve Step
   • Convert query to embedding
   • Search vector store
   • Find top-K similar chunks
   ↓
4. RetrieverEvent (nodes=[...])
   ↓
5. Synthesize Step
   • Combine retrieved chunks
   • Generate prompt for LLM
   • Stream response tokens
   ↓
6. StopEvent (result=response)
   ↓
7. User sees streamed answer
```

### Component Interactions

```
┌──────────────┐
│   User Query │
└──────┬───────┘
       │
       ▼
┌──────────────────────┐
│  HuggingFace         │
│  Embedding Model     │
│  (BAAI/bge-small)    │
└──────┬───────────────┘
       │ (query embedding)
       ▼
┌──────────────────────┐
│  Vector Store        │
│  • Cosine similarity │
│  • Top-K selection   │
└──────┬───────────────┘
       │ (relevant chunks)
       ▼
┌──────────────────────┐
│  Ollama LLM          │
│  (llama2)            │
│  • Context + Query   │
│  • Generate answer   │
└──────┬───────────────┘
       │ (streaming tokens)
       ▼
┌──────────────────────┐
│  User sees answer    │
└──────────────────────┘
```

## 📊 Workflow Events

### Event Types

#### 1. StartEvent
```python
# Ingest trigger
StartEvent(dirname="data")

# Query trigger
StartEvent(query="What is RAG?", index=vector_index)
```

#### 2. RetrieverEvent
```python
# Custom event carrying retrieved nodes
class RetrieverEvent(Event):
    nodes: list[NodeWithScore]
```

#### 3. StopEvent
```python
# Final result
StopEvent(result=response_object)
```

### Event Flow

```python
# Ingest Flow
StartEvent(dirname="data")
  → ingest()
  → StopEvent(result=index)

# Query Flow
StartEvent(query="...", index=...)
  → retrieve()
  → RetrieverEvent(nodes=[...])
  → synthesize()
  → StopEvent(result=response)
```

## 🛠️ Troubleshooting

### HuggingFace Token Issues

**Error: "HUGGINGFACE_TOKEN not found"**
```bash
# Check .env file exists
ls -la .env

# Verify contents
cat .env

# Ensure format is correct
HUGGINGFACE_TOKEN=hf_your_token_here
# No quotes, no spaces around =
```

**Error: "401 Unauthorized"**
- Token might be invalid or expired
- Create a new token on HuggingFace
- Ensure token has "read" permission
- Copy the full token including `hf_` prefix

### Ollama Connection Issues

**Error: "Connection refused" or "Ollama not responding"**
```bash
# Check if Ollama is running
ollama list

# If not, start Ollama
ollama serve

# Verify model is downloaded
ollama pull llama2

# Test model directly
ollama run llama2 "Hello"
```

**Error: "Model not found"**
```bash
# List available models
ollama list

# Pull the model you need
ollama pull llama2
```

### Memory Issues

**Error: "Out of memory" or system freezing**

```python
# Use smaller models
workflow = RAGWorkflow(model_name="llama2")  # Not llama2:13b

# Use smaller embedding model
workflow = RAGWorkflow(
    embedding_model="sentence-transformers/all-MiniLM-L6-v2"
)

# Reduce retrieval chunks
retriever = index.as_retriever(similarity_top_k=1)  # Instead of 5
```

### No Documents Found

**Error: "Index is empty"**
```bash
# Verify data directory exists
ls -la data/

# Check files are present
ls -la data/*.pdf data/*.txt

# Try absolute path
await workflow.ingest_documents("/full/path/to/data")
```

### Slow Performance

**Issue: Queries take too long**

```python
# Use GPU acceleration for embeddings (if available)
workflow = RAGWorkflow(
    embedding_model="BAAI/bge-small-en-v1.5",
)

# Reduce chunk retrieval
retriever = index.as_retriever(similarity_top_k=2)

# Use faster model
workflow = RAGWorkflow(model_name="phi")  # Smaller, faster
```

### Import Errors

**Error: "No module named 'llama_index'"**
```bash
pip install --upgrade llama-index

# Install all subpackages
pip install llama-index-llms-ollama llama-index-embeddings-huggingface
```

### Jupyter Notebook Issues

**Error: "Event loop is already running"**

The code already handles this with `nest_asyncio`, but if issues persist:

```python
import nest_asyncio
nest_asyncio.apply()

# Then run normally
await workflow.ingest_documents("data")
```

## 🎯 Use Cases

### 1. Research Assistant

```python
# Index research papers
await workflow.ingest_documents("research_papers/")

# Ask research questions
queries = [
    "What are the key findings?",
    "What methodology was used?",
    "What are the limitations?",
    "How does this compare to prior work?"
]
```

### 2. Documentation Q&A

```python
# Index technical documentation
await workflow.ingest_documents("docs/")

# Answer user questions
result = await workflow.query("How do I configure the API?")
```

### 3. Legal Document Analysis

```python
# Index legal documents
await workflow.ingest_documents("contracts/")

# Extract specific information
result = await workflow.query("What are the termination clauses?")
```

### 4. Customer Support

```python
# Index knowledge base
await workflow.ingest_documents("knowledge_base/")

# Answer customer questions
result = await workflow.query("How do I reset my password?")
```

### 5. Code Documentation

```python
# Index codebase and docs
await workflow.ingest_documents("codebase/")

# Answer developer questions
result = await workflow.query("How does the authentication module work?")
```

## 🚀 Advanced Features

### Persistent Storage

```python
from llama_index.core import StorageContext, load_index_from_storage

# Save index
workflow.index.storage_context.persist(persist_dir="./storage")

# Load index later
storage_context = StorageContext.from_defaults(persist_dir="./storage")
workflow.index = load_index_from_storage(storage_context)
```

### Metadata Filtering

```python
from llama_index.core import Document

# Add metadata during ingestion
documents = SimpleDirectoryReader("data").load_data()
for doc in documents:
    doc.metadata = {"source": "research", "year": 2024}

# Filter during retrieval
from llama_index.core.vector_stores import MetadataFilters, ExactMatchFilter

filters = MetadataFilters(
    filters=[ExactMatchFilter(key="year", value=2024)]
)
retriever = index.as_retriever(filters=filters)
```

### Custom Chunking

```python
from llama_index.core.node_parser import SimpleNodeParser

# Configure chunking
node_parser = SimpleNodeParser.from_defaults(
    chunk_size=512,  # Tokens per chunk
    chunk_overlap=50  # Overlap between chunks
)

# Apply during ingestion
documents = SimpleDirectoryReader("data").load_data()
nodes = node_parser.get_nodes_from_documents(documents)
index = VectorStoreIndex(nodes)
```

### Multi-Query

```python
from llama_index.core.query_engine import RetrieverQueryEngine

# Create query engine
query_engine = index.as_query_engine(
    similarity_top_k=3,
    response_mode="compact"
)

# Run multiple queries
responses = []
for query in ["Q1", "Q2", "Q3"]:
    response = query_engine.query(query)
    responses.append(response)
```

## 📊 Performance Optimization

### Speed Improvements

1. **Use GPU for Embeddings**
   ```python
   embed_model = HuggingFaceEmbedding(
       model_name="BAAI/bge-small-en-v1.5",
       device="cuda"  # Use GPU
   )
   ```

2. **Reduce Chunk Size**
   ```python
   retriever = index.as_retriever(similarity_top_k=2)  # Fewer chunks
   ```

3. **Use Faster Models**
   ```python
   workflow = RAGWorkflow(model_name="phi")  # Smaller model
   ```

4. **Cache Embeddings**
   ```python
   # Save index to avoid re-embedding
   index.storage_context.persist("./cache")
   ```

### Memory Optimization

1. **Smaller Models**: Use `llama2` (7B) instead of `llama2:13b`
2. **Batch Processing**: Process documents in smaller batches
3. **Clear Memory**: Delete unused objects
   ```python
   import gc
   del workflow
   gc.collect()
   ```

## 🤝 Contributing

Contributions welcome! Ideas:

- [ ] Add support for more document formats
- [ ] Implement citation/source tracking
- [ ] Add conversation history
- [ ] Create web UI interface
- [ ] Add evaluation metrics
- [ ] Implement hybrid search (vector + keyword)
- [ ] Add query rewriting
- [ ] Create Docker container
- [ ] Add monitoring/logging
- [ ] Implement multi-language support

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- **LlamaIndex**: RAG framework and workflow engine
- **Ollama**: Local LLM runtime
- **HuggingFace**: Embedding models
- **BGE Embeddings**: High-quality embedding models

## 📞 Support

- **Documentation**: [LlamaIndex Docs](https://docs.llamaindex.ai)
- **Ollama**: [ollama.ai](https://ollama.ai)
- **Issues**: Report bugs via GitHub issues

## 🗺️ Roadmap

### Current (v1.0)
- [x] Basic RAG workflow
- [x] Ollama integration
- [x] HuggingFace embeddings
- [x] Streaming responses

### Next (v1.1)
- [ ] Persistent storage
- [ ] Metadata filtering
- [ ] Citation tracking
- [ ] Web UI

### Future (v2.0)
- [ ] Multi-modal support (images, audio)
- [ ] Hybrid search
- [ ] Query optimization
- [ ] Production deployment guide

## 💡 Tips & Best Practices

### Document Preparation
1. **Clean Text**: Remove headers/footers
2. **Consistent Format**: Use similar file types
3. **Metadata**: Add relevant metadata tags
4. **Size**: Keep documents under 10MB each

### Query Optimization
1. **Be Specific**: Ask detailed questions
2. **Context**: Include relevant context in queries
3. **Iterate**: Refine questions based on responses
4. **Keywords**: Use terms from your documents

### Model Selection
1. **Speed vs Quality**: `phi` (fast) vs `llama2:13b` (accurate)
2. **Task Match**: Use `codellama` for code questions
3. **Resource Budget**: Consider RAM/GPU limits
4. **Testing**: Test different models for your use case

---

**Made with ❤️ for intelligent document Q&A**

*Star ⭐ this repository if you find it useful!*
