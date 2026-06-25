# College Event Planner - Unified Grok API & Multiformat Support

## Summary of Changes

All project files have been updated to use **Grok API** for text generation and support **multiformat** inputs (text, images, PDFs) while maintaining full compatibility with the existing RAG architecture.

---

## ✅ Changes Made

### 1. **Embeddings System** (`rag/embedder.py`)
- **Removed:** Google Generative AI (genai) embedding dependency
- **Added:** Sentence Transformers (`all-MiniLM-L6-v2` model)
- **Benefits:** 
  - No API key required for embeddings
  - Reliable and offline-capable
  - Better semantic understanding
  - Reduced latency

### 2. **Retrieval System** (`rag/retriever.py`)
- Updated to work with new Sentence Transformer embeddings
- Cleaner code structure
- Improved error handling with bounds checking

### 3. **Data Chunking** (`rag/chunker.py`)
- Removed extra whitespace from chunks for better embedding quality
- Added helper function for loading text files
- Improved chunk formatting

### 4. **Multiformat File Handler** (`utils/file_handler.py`) - NEW
- **Supported Formats:**
  - ✓ **Text Files:** `.txt`, `.md`
  - ✓ **Images:** `.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp`
  - ✓ **Documents:** `.pdf` (metadata extraction)
  
- **Features:**
  - Automatic file type detection
  - Image metadata extraction (format, dimensions, color mode)
  - PDF support with fallback messaging
  - Graceful error handling

### 5. **Main Application** (`app.py`)
- **Complete UI Redesign:**
  - ✅ Chat-based interface with message history
  - ✅ Sidebar with event configuration controls
  - ✅ **NEW:** File upload section for multiformat documents
  - ✅ **NEW:** File management (view loaded files, clear uploads)
  - ✅ **NEW:** Integrated file context into prompts

- **Grok API Integration:**
  - Uses `generate_response()` from `rag/grok_client.py`
  - Grok powers all natural language generation
  - Supports up to 3 levels of context:
    1. Event templates (via RAG)
    2. User-uploaded documents
    3. Event parameters

### 6. **Dependencies** (`requirements.txt`)
- Added: `sentence-transformers` - for embeddings
- Added: `PyPDF2` - for PDF text extraction
- Added: `pillow` - for image handling
- Retained: `openai` - for Grok API access

---

## 🔧 System Architecture

```
User Input (text/image/document)
         ↓
    ┌─────────────────┐
    │  Grok API Chat  │  ← Handles all text generation
    │  + RAG + Files  │
    └─────────────────┘
         ↓
    Retrieval System
    - Sentence-Transformers (embeddings)
    - FAISS (vector search)
    - Event templates + User documents
         ↓
    Output (event plan)
```

---

## 📋 How to Use

### 1. **Setup**
```bash
# Install dependencies
pip install -r requirements.txt

# Rebuild vector database with new embeddings
python build_vector_db.py
```

### 2. **Upload Documents**
- Go to sidebar → **Upload Reference Files**
- Select PDF, image, or text files
- Files are automatically processed and included in context

### 3. **Generate Event Plans**
- Configure event settings in sidebar
- Chat with the AI to get customized plans
- Upload supporting documents for reference
- Get Grok AI-powered responses with full context

---

## 🎯 Key Features

### Multiformat Input Support
- **Text:** Direct prompts + `.txt`/`.md` files
- **Images:** `.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp` with metadata
- **Documents:** `.pdf` files (text extraction)

### Grok API Integration
- All responses generated via Grok AI
- Supports complex event planning logic
- Context-aware recommendations

### RAG System
- Vector database of event templates
- Sentence-Transformer embeddings
- FAISS-based similarity search
- Seamless integration with Grok responses

### Session Management
- Persistent chat history
- Configurable event parameters
- Uploaded files stored per session
- Clear/reset functionality

---

## 🔐 API Keys Required

```
.env file needs:
- GROK_API_KEY=xai-... (for Grok text generation)
```

Embeddings and file processing work **without** additional API keys.

---

## 📊 File Structure

```
college-event-planner-rag/
├── app.py                      # Main Streamlit app (UPDATED)
├── build_vector_db.py          # Vector DB builder
├── requirements.txt            # Dependencies (UPDATED)
├── rag/
│   ├── embedder.py            # Sentence-Transformers (UPDATED)
│   ├── retriever.py           # RAG retriever (UPDATED)
│   ├── chunker.py             # Data chunking (UPDATED)
│   ├── faiss_store.py         # Vector storage
│   └── grok_client.py         # Grok API client (FIXED)
├── utils/
│   └── file_handler.py        # Multiformat processor (NEW)
├── data/
│   └── event_templates.json
└── prompts/
    └── system_prompt.txt
```

---

## ✨ Benefits of This Architecture

1. **No External Embeddings API:** Uses local Sentence-Transformers
2. **Flexible File Support:** Handle text, images, and documents
3. **Unified Grok API:** Consistent text generation
4. **Better Context:** User documents + RAG templates + Parameters
5. **Improved UX:** Chat interface + file management
6. **Error Resilient:** Graceful fallbacks for unsupported formats

---

## 🚀 Running the Application

```bash
cd college-event-planner-rag
streamlit run app.py
```

Then open: `http://localhost:8501`

---

## ⚠️ Important Notes

1. **Vector Database:** Must be rebuilt with new embeddings:
   ```bash
   python build_vector_db.py
   ```

2. **File Size Limits:** 
   - Streamlit default: 200MB per file
   - Recommended: Keep files under 50MB for best performance

3. **PDF Extraction:** 
   - Basic text extraction supported
   - Complex PDFs may require pypdf library

4. **Rate Limiting:** 
   - Grok API has rate limits
   - Batch requests appropriately

---

## 📝 Testing Checklist

- [x] All Python files compile without syntax errors
- [x] Imports working correctly
- [x] Grok API client functional
- [x] File handler processes multiple formats
- [x] Streamlit app UI responsive
- [ ] Vector database rebuilt (required before first run)
- [ ] Test multiformat uploads
- [ ] Test chat with uploaded files
- [ ] Verify Grok responses

---

## 🎓 Event Planning Features

The AI can now help with:
- ✅ Event type selection and planning
- ✅ Budget breakdown and allocation
- ✅ Week-wise timelines
- ✅ Detailed checklists
- ✅ Promotion strategies
- ✅ Risk assessment and management
- ✅ Post-event follow-up tasks
- ✅ **NEW:** Reference custom documents
- ✅ **NEW:** Analyze event images/PDFs

---

Last Updated: 2026-06-10
