# ATS Resume Analyzer

A command-line tool that uses Docker Model Runner and Gemma 3 to compare resumes with a job description.

## Features

- Reads job descriptions and resumes from `.txt`, `.docx`, and `.pdf` files
- Analyzes multiple resumes against a job description
- Asks the model for an ATS score, matching skills, missing skills or keywords, and recommendations
- Opens an interactive, stateless career-advice chat after the resume analyses

> [!NOTE]
> PDF extraction only works for PDFs containing embedded text. Scanned image PDFs require OCR before this tool can read them.

## Setup

### 1. Enable Docker Model Runner

Install a version of Docker Desktop that supports [Docker Model Runner](https://docs.docker.com/ai/model-runner/), then:

1. In Docker Desktop, open **Settings > AI**.
2. Enable **Docker Model Runner** and **host-side TCP support**.
3. Pull the model:

   ```bash
   docker model pull ai/gemma3:latest
   ```

Docker Model Runner loads the pulled model on demand. The application connects to its OpenAI-compatible API at `http://localhost:12434/engines/v1`.

### 2. Create a Python Environment

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate it:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Create the input folders if they do not exist:

```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force job, resumes
```

```bash
# macOS or Linux
mkdir -p job resumes
```

Place at least one job description in `job/` and one or more resumes in `resumes/`, then run:

```bash
python docker.py
```

The script reads the first supported file it finds in `job/`, analyzes every supported file in `resumes/`, prints the model responses, and then starts interactive chat. Type `exit` to quit.

The interactive chat does not retain the job description, resume analyses, or previous chat messages as context.

## Folder Structure

```text
.
|-- docker.py          # CLI entry point and Docker Model Runner client
|-- readers.py         # .txt, .docx, and .pdf text extraction
|-- analyses.py        # Resume analysis prompt and API call
|-- requirements.txt   # Python dependencies
|-- job/               # Runtime input; create locally
`-- resumes/           # Runtime input; create locally
```

## Requirements

- Docker Desktop with Docker Model Runner and host-side TCP support enabled
- The `ai/gemma3:latest` model pulled locally
- Python 3.10 or newer

Python package dependencies are listed in `requirements.txt`.
