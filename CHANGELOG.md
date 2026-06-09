# Changelog

All notable changes to Python code, resumes, and job descriptions are documented here.

## [Unreleased]

### Added
- PDF file support for both resumes and job descriptions
- `read_pdf()` function using PyPDF2 library
- `requirements.txt` file with all Python dependencies
- `.gitignore` file with Python and IDE exclusions
- Comprehensive Docker Desktop setup instructions in README
- Step-by-step model installation guide for `ai/gemma3:latest`

### Changed
- Updated `get_job_description()` to handle .pdf files
- Updated `analyze_resume()` to process PDF resumes
- Modified file discovery to include .pdf files in both job and resumes folders
- Updated README.md with PDF support documentation and Docker Desktop prerequisites
- Updated all steering files (tech.md, structure.md, product.md) to reflect PDF support
- Restructured README setup section into clear steps (Docker, Python, Run)

### Dependencies
- Added PyPDF2 to project dependencies

---

*This changelog is automatically maintained by the Python & Resume/Job Watcher hook.*
