# ATS Resume Analyzer

An AI-powered tool that analyzes resumes against job descriptions and provides ATS (Applicant Tracking System) scores.

## Features

- Reads resumes from `.docx`, `.txt`, or `.pdf` files
 - Reads resumes from `.docx`, `.txt`, or `.pdf` files
 - Modular structure: file readers and analysis logic are split into `readers.py` and `analyses.py`
- Analyzes multiple resumes against a job description
- Provides ATS scores (0-100)
- Identifies matching and missing skills
- Offers improvement recommendations
- Interactive chat mode for follow-up questions

## Setup

### Step 1: Docker Desktop Setup

**IMPORTANT:** This application requires Docker Desktop with AI capabilities.

1. **Update Docker Desktop** to the latest version that supports AI features
2. **Install the AI model locally:**
   - Open Docker Desktop
   - Navigate to the AI/ML or Models section
   - Search for and pull the model: `ai/gemma3:latest`
   - Wait for the download to complete
3. **Start the model** and verify it's running on `http://localhost:12434`

### Step 2: Python Environment

1. Activate the Python virtual environment:
   ```bash
   docker\Scripts\activate.bat
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Step 3: Run the Application

Once Docker Desktop is updated, the model is installed and running, you can proceed to use the application.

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
├── readers.py         # Helpers to read .docx, .pdf, and .txt files
├── analyses.py        # Resume analysis logic (calls the AI client)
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
