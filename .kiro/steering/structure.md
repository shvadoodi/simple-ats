---
inclusion: always
---

# Architecture & Patterns

## Project Structure

Flat layout with executables at root:
- `docker.py` - ATS Resume Analyzer (Python)
- `slides.html` - Resource allocation slider (HTML)
- `resumes/` - Input resume files (.docx, .txt, .pdf)
- `job/` - Job description files (.docx, .txt, .pdf)
- `requirements.txt` - Python dependencies
- `docker/` - Python venv (do not modify)

## Python Code Style

**File Operations:**
- Always use `pathlib.Path` for file paths
- Support `.docx`, `.txt`, and `.pdf` formats
- File discovery: `Path("folder").glob("*.ext")`

**Error Handling:**
- Isolate errors per file in batch operations
- Continue processing remaining files on error
- Include filename in all error messages
- Provide actionable error messages with next steps

**Code Organization:**
- Keep all logic in `docker.py` (single file)
- Use helper functions for format-specific operations
- Show progress indicators for batch operations

## HTML Code Style

- Single-file architecture (all code inline)
- External dependencies only via CDN
- No separate CSS or JS files
