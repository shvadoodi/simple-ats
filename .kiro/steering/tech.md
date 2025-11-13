---
inclusion: always
---

# Technology Stack

## Python Environment

- Python 3.10 venv located in `docker/` folder (legacy name, unrelated to Docker)
- **CRITICAL:** Never recreate, delete, or modify the venv - it's version-controlled
- Dependencies: `openai`, `python-docx`, `PyPDF2`, `httpx`, `tqdm`, `distro`
- All dependencies listed in `requirements.txt`
- Use `pathlib.Path` for all file operations (cross-platform)
- Display paths with Windows backslashes (`\`) in user messages

## AI Configuration

- Endpoint: `http://localhost:12434/engines/v1`
- Model: `ai/gemma3:latest`
- Handle connection failures with clear troubleshooting steps

## HTML Stack

- Vanilla JavaScript + HTML5 only
- Bootstrap 5.3.3 via CDN (no local files)
- All CSS and JavaScript must be inline in the HTML file
- No build tools, npm, webpack, or Node.js
- Opens directly in browser without compilation
