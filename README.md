# ATS Resume Analyzer

An AI-powered tool that analyzes resumes against job descriptions and provides ATS (Applicant Tracking System) scores.

## Features

- Reads resumes from `.docx`, `.txt`, or `.pdf` files
- Analyzes multiple resumes against a job description
- Provides ATS scores (0-100)
- Identifies matching and missing skills
- Offers improvement recommendations
- Interactive chat mode for follow-up questions

## Setup

### Prerequisites

1. **Install Docker Desktop** and enable the AI features
2. **Pull the Gemma3 model** locally in Docker Desktop:
   - Open Docker Desktop
   - Navigate to the AI/ML section
   - Pull the `ai/gemma3:latest` model
   - Ensure the model is running on `http://localhost:12434`

### Python Environment

1. Activate the Python virtual environment:
   ```bash
   docker\Scripts\activate.bat
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place your job description file in the `job/` folder (supports `.txt`, `.docx`, or `.pdf`)
2. Place resume files in the `resumes/` folder (supports `.txt`, `.docx`, or `.pdf`)
3. Run the analyzer:
   ```bash
   python docker.py
   ```

The script will:
- Automatically read the job description
- Analyze each resume found in the resumes folder
- Display ATS scores and recommendations
- Enter interactive chat mode for questions

## Folder Structure

```
/
├── docker.py          # Main ATS analyzer script
├── resumes/           # Place resume files here
├── job/               # Place job description here
└── docker/            # Python virtual environment
```

## Requirements

### System Requirements
- Docker Desktop with AI features enabled
- Gemma3 model (`ai/gemma3:latest`) installed locally
- Python 3.10

### Python Dependencies
- openai
- python-docx
- PyPDF2
- httpx
- tqdm
- distro

All Python dependencies are listed in `requirements.txt` and can be installed with:
```bash
pip install -r requirements.txt
```
