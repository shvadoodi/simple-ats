from readers import read_docx, read_pdf, read_text_file

def analyze_resume(client, resume_path, job_description):
    """Analyze a resume against the job description using AI."""
    print(f"\nAnalyzing: {resume_path.name}")
    
    if resume_path.suffix == ".docx":
        resume_text = read_docx(resume_path)
    elif resume_path.suffix == ".pdf":
        resume_text = read_pdf(resume_path)
    else:
        resume_text = read_text_file(resume_path)
    
    prompt = f"""You are an ATS (Applicant Tracking System) expert. Analyze the following resume against the job description and provide:
1. ATS Score (0-100)
2. Key matching skills
3. Missing skills or keywords
4. Recommendations for improvement

Job Description:
{job_description}

Resume:
{resume_text}

Provide a structured analysis."""

    response = client.chat.completions.create(
        model="ai/gemma3:latest",
        messages=[
            {"role": "system", "content": "You are an ATS expert who analyzes resumes against job descriptions."},
            {"role": "user", "content": prompt}
        ],
    )
    
    return response.choices[0].message.content
