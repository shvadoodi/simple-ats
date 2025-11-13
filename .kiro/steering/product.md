---
inclusion: always
---

# Product Requirements

## ATS Resume Analyzer (docker.py)

**Purpose:** AI-powered resume analysis against job descriptions

**Workflow:**
1. Load first `.docx`, `.txt`, or `.pdf` file from `job/` folder as job description
2. Batch process all resume files in `resumes/` folder
3. Output per resume: ATS score, matching skills, missing keywords, improvement recommendations
4. Enter interactive chat mode for follow-up questions (type "exit" to quit)

**User Experience:**
- Display progress indicators during batch processing
- Continue processing on individual file errors (don't fail entire batch)
- Show clear error messages with actionable next steps
- Handle missing folders/files gracefully

## Resource Balance Slider (slides.html)

**Purpose:** Interactive proportional resource allocation visualization

**Behavior:**
- Three sliders (Time, Money, Energy) always sum to 100%
- Adjusting one slider proportionally redistributes the other two
- Real-time updates with visual feedback
- Dark theme UI
