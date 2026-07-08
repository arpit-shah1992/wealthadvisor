# Local RAG Agent

A private, locally-hosted Retrieval-Augmented Generation (RAG) agent powered by Google ADK and ChromaDB. This agent answers questions based on your personal documents and knowledge base without sending data to external servers.

## Features

✨ **Multi-Format Document Support**
- Word documents (.docx)
- PDF files (.pdf)
- Plain text (.txt)
- Markdown files (.md)

🔐 **Complete Privacy**
- All documents stored locally in ChromaDB vector database
- No data sent to external services
- Your knowledge base remains on your machine

🧠 **Intelligent Search**
- Semantic search using embeddings
- Returns top 3 most relevant document snippets
- Recursive chunking for optimal context windows

⚡ **Easy Setup**
- Simple configuration
- Automatic document indexing
- Built-in error handling

## Wealth Management Advisory Agent

This repository now includes `agent.py`, a small Wealth Management Advisory Agent (`wealth_co_pilot`) built with Google ADK. It demonstrates how to wire simple, secure tools into an ADK `Agent` for internal-use advisory workflows. The agent provides two example tools:
- `get_client_profile(client_id)` — fetches a client's CRM-like profile (mock data included).
- `get_target_allocation(risk_profile)` — returns approved model portfolio allocations.

Run the advisory agent directly with:

```bash
python agent.py
```

The agent is intended as an example integration and uses simulated/mock client data inside `agent.py`.
## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup

1. Clone or download this project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your Google ADK credentials (if required by your setup)

## Project Structure

```
localRAGAgent/
├── agent.py              # Main agent configuration and document indexing
├── server.py             # Server implementation for the agent
├── requirements.txt      # Python dependencies
├── source_docs/          # Your document storage (where you add files)
│   └── Mitigating Bias in AI for Global Financial Institutions.docx
├── chroma_db/            # Vector database storage (auto-created)
│   └── chroma.sqlite3
└── README.md            # This file
```

## Usage

### Adding Documents

Simply place your documents in the `source_docs/` folder:

```bash
# Supported formats
source_docs/
├── my_notes.txt
├── research.pdf
├── report.docx
└── guide.md
```

### Running the Agent

The agent automatically indexes documents on startup:

```bash
python agent.py
```

Or start the server:
```bash
python server.py
```

### Querying Documents

Ask the agent questions about your documents:

```
"What are the challenges of mitigating bias in AI?"
"Summarize the key points from my notes"
"What does the document say about X?"
```

The agent will:
1. Search the knowledge base using semantic search
2. Retrieve top 3 relevant document chunks
3. Generate an answer based on retrieved information
4. Clearly indicate if information isn't found

## How It Works

### Document Indexing Pipeline

1. **Text Extraction**: Extracts text from supported document formats
2. **Chunking**: Splits documents into 500-character chunks with 50-character overlap
3. **Embeddings**: Converts text chunks into vector embeddings
4. **Storage**: Saves chunks and embeddings to local ChromaDB database

### Query Process

1. User submits a question
2. Agent searches knowledge base using semantic similarity
3. Retrieves top 3 matching document chunks
4. Generates response based on retrieved context
5. Returns answer with source information

## Configuration

### Document Chunking

Edit the chunk settings in `agent.py`:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,      # Character size of each chunk
    chunk_overlap=50     # Overlap between chunks
)
```

### Search Results

Adjust number of results returned in `search_knowledge_base()`:

```python
results = collection.query(
    query_texts=[query],
    n_results=3  # Change this number
)
```

### Model Configuration

The agent uses Google's Gemini 2.5 Flash model. To change:

```python
root_agent = Agent(
    model="gemini-2.5-flash",  # Change model here
    ...
)
```

## Supported Document Formats

| Format | Extension | Support |
|--------|-----------|---------|
| Word | .docx | ✅ Full |
| PDF | .pdf | ✅ Full |
| Text | .txt | ✅ Full |
| Markdown | .md | ✅ Full |

**Note**: PDFs with scanned images (not text) won't be indexed properly. Use OCR tools to convert scanned PDFs to searchable text first.

## Troubleshooting

### "No relevant internal documents found" Response

**Problem**: Agent can't find information in your documents

**Solutions**:
- Ensure documents are in the `source_docs/` folder
- Check that documents use supported formats (.txt, .docx, .pdf, .md)
- Verify document contains the information (PDFs with images may not work)
- Restart the agent to trigger re-indexing

### Documents Not Being Indexed

**Check**:
1. File is in `source_docs/` folder
2. File has correct extension (.txt, .docx, .pdf, .md)
3. File is readable and not corrupted
4. Check console output for error messages

### Slow Query Performance

**Optimization**:
- Reduce chunk_size to create more granular chunks
- Reduce n_results to search fewer documents initially
- Delete and recreate the `chroma_db/` folder to rebuild the index

## Customization

### Adding More Document Types

Edit the `extract_text()` function in `agent.py` to add support for new formats:

```python
elif ext == ".rtf":
    return extract_text_from_rtf(filepath)
```

### Changing Agent Instructions

Modify the `instruction` parameter in the `root_agent` configuration to customize agent behavior:

```python
instruction="""
Your custom instructions here...
"""
```

### Adjusting Search Behavior

Modify the `search_knowledge_base()` function to add filters, reranking, or custom processing.

## Performance Tips

1. **Organize documents**: Group related documents by topic
2. **Use descriptive filenames**: Helps track document sources
3. **Regular cleanup**: Remove outdated documents from `source_docs/`
4. **Optimal chunk size**: 500 characters works well for most use cases
5. **Limit search results**: 3-5 results usually sufficient

## Dependencies

- **google-adk**: Google's Agent Development Kit
- **chromadb**: Vector database for embeddings
- **langchain-text-splitters**: Text chunking utilities
- **python-docx**: Word document processing
- **pypdf**: PDF processing
- **python-dotenv**: Environment variable management
- **mcp**: Model Context Protocol
- **pytrends**: Trending data analysis

## Limitations

- ⚠️ Vector embeddings have a context window limit
- ⚠️ Scanned PDF images are not searchable (need OCR)
- ⚠️ Very large documents may need more granular chunking
- ⚠️ Search quality depends on document clarity and relevance

## Future Enhancements

- [ ] Multi-language support
- [ ] Document metadata indexing
- [ ] Custom embedding models
- [ ] Similarity scoring display
- [ ] Document update notifications
- [ ] Batch document processing
- [ ] Query result caching

## License

This project is provided as-is for local use.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review error messages in console output
3. Verify document formats and locations
4. Check that all dependencies are installed

---

**Last Updated**: July 2026
**Status**: Active Development
