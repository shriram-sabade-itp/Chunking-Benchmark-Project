# Edge Case Matrix — Chunking Benchmark Tool

| Module | Edge Case | Cause | Expected Behavior | Handling Implemented |
|---|---|---|---|---|
| File Upload | No file uploaded | User clicks benchmark without upload | Show error and stop execution | `st.error()` + `st.stop()` |
| File Upload | Unsupported file type | User uploads unsupported extension | Ignore file safely | Extension validation |
| File Upload | Corrupted PDF | Broken/incomplete PDF structure | Skip file without crashing | `try-except` in `load_pdf()` |
| File Upload | Corrupted DOCX | Invalid DOCX archive | Skip safely | `try-except` in `load_docx()` |
| File Upload | Empty TXT file | Blank document | Return empty string | Safe empty return |
| File Upload | UTF-8 decode failure | Encoding mismatch | Fallback to latin-1 | Encoding fallback |
| File Upload | Missing temporary file | File write/read issue | Return `None` safely | `Path.exists()` |
| File Upload | Uppercase extension | `.PDF`, `.DOCX` | Still load correctly | `.suffix.lower()` |
| Preprocessing | Empty combined text | All files unreadable | Stop execution | Empty text validation |
| Preprocessing | Excess whitespace | PDFs often contain spacing issues | Normalize text | Regex cleanup |
| Chunking | Very small document | Document shorter than chunk size | Return single chunk | Safe chunk generation |
| Chunking | Empty text | No valid content | Return empty chunk list | Input validation |
| Fixed Chunking | Large chunk size | Chunk size > document size | Single chunk generated | Safe slicing |
| Recursive Chunking | Excessive overlap | Overlap close to chunk size | Still generate chunks | LangChain handling |
| Recursive Chunking | No separators found | Poor formatting | Fallback splitting | Recursive fallback |
| Semantic Chunking | Single sentence document | No semantic boundaries | Return entire text | Early return |
| Semantic Chunking | Low sentence similarity | Topic changes frequently | More chunks created | Similarity threshold |
| Semantic Chunking | Embedding generation failure | Model/runtime issue | Skip strategy safely | `try-except` |
| Semantic Chunking | Very large document | High embedding cost | Slower execution | Acceptable for benchmarking |
| Unstructured Chunking | Parser failure | Unsupported formatting | Return full text | Fallback return |
| Unstructured Chunking | Empty parsed elements | No extractable structure | Return original text | Safe fallback |
| Embeddings | Empty chunks | Chunker produced nothing | Skip evaluation | Validation check |
| Embeddings | Embedding model unavailable | Missing model download | Show runtime error | Exception handling |
| Retrieval | Empty query | User enters blank query | Stop execution | Query validation |
| Retrieval | No relevant chunks | Ground truth mismatch | Return zero metrics | Safe fallback |
| Retrieval | `top_k` > chunk count | Small chunk set | Adjust `top_k` dynamically | `min(top_k, len(...))` |
| Retrieval | Duplicate retrieved chunks | Similar chunk embeddings | Metrics still computed | Set intersection |
| Retrieval | Similarity ties | Equal cosine scores | Stable ranking | NumPy argsort |
| Precision | Division by zero | No retrieved chunks | Return 0 | Safe conditional division |
| Recall | Division by zero | No relevant chunks | Return 0 | Safe conditional division |
| MRR | No relevant result retrieved | Query mismatch | MRR = 0 | Default initialization |
| Hit Rate | No relevant chunk found | Retrieval failure | Hit rate = 0 | Boolean handling |
| Semantic Coherence | Single chunk only | No neighboring chunk | Return 0 | Early return |
| Semantic Coherence | Empty embeddings | No embeddings generated | Return 0 | Validation |
| Redundancy | Duplicate chunks | Overlapping chunking | Higher redundancy score | Set comparison |
| Visualization | Empty results dataframe | All strategies failed | Stop plotting | Results validation |
| Visualization | Missing metric column | Metric generation failure | Prevent chart crash | Structured results |
| Visualization | Very large chunk counts | Pie chart clutter | Still render | Plotly auto handling |
| Visualization | Wide tables | Many metrics | Use full width | `use_container_width=True` |
| Streamlit UI | Multiple benchmark clicks | User re-runs rapidly | Recompute safely | Stateless execution |
| Streamlit UI | Large document uploads | High memory usage | Slower execution | Acceptable for prototype |
| Streamlit UI | Model loading delay | SBERT initialization | Initial startup lag | One-time model load |
| Ground Truth | Query not present in labels | Unsupported benchmark query | Return zero metrics | Ground truth validation |
| Ground Truth | Keywords absent in chunks | Chunk mismatch | Zero recall | Safe fallback |
| Ground Truth | Different chunk boundaries | Strategy variation | Keyword matching instead of indices | Strategy-independent relevance |
| Benchmark Logic | Same metrics across queries | Weak heuristic relevance | Use manual ground truth | Improved evaluator |
| Benchmark Logic | Too many chunks generated | Small semantic threshold | Higher redundancy | Observable through metrics |
| Benchmark Logic | Too few chunks generated | Large chunk size | Lower recall | Observable through metrics |
