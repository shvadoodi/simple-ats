import openai
from pathlib import Path
from readers import read_docx, read_pdf, read_text_file
from analyses import analyze_resume

base_url = "http://localhost:12434/engines/v1"

client = openai.OpenAI(
    base_url=base_url,
    api_key="docker"
)

def get_job_description():
    """Read job description from the job folder."""
    job_folder = Path("job")
    if not job_folder.exists():
        print("Error: 'job' folder not found.")
        return None
    
    # Look for .txt, .docx, or .pdf files
    job_files = list(job_folder.glob("*.txt")) + list(job_folder.glob("*.docx")) + list(job_folder.glob("*.pdf"))
    
    if not job_files:
        print("Error: No job description files found in 'job' folder.")
        return None
    
    job_file = job_files[0]
    print(f"Reading job description from: {job_file.name}")
    
    if job_file.suffix == ".docx":
        return read_docx(job_file)
    elif job_file.suffix == ".pdf":
        return read_pdf(job_file)
    else:
        return read_text_file(job_file)

def main():
    print("=== ATS Resume Analyzer ===\n")
    
    # Get job description
    job_description = get_job_description()
    if not job_description:
        return
    
    # Check resumes folder
    resumes_folder = Path("resumes")
    if not resumes_folder.exists():
        print("Error: 'resumes' folder not found.")
        return
    
    # Get all resume files
    resume_files = list(resumes_folder.glob("*.docx")) + list(resumes_folder.glob("*.txt")) + list(resumes_folder.glob("*.pdf"))
    
    if not resume_files:
        print("Error: No resume files found in 'resumes' folder.")
        return
    
    print(f"Found {len(resume_files)} resume(s) to analyze.\n")
    
    # Analyze each resume
    for resume_file in resume_files:
        try:
            analysis = analyze_resume(client, resume_file, job_description)
            print(f"\n{'='*60}")
            print(f"Analysis for: {resume_file.name}")
            print('='*60)
            print(analysis)
            print('='*60)
        except Exception as e:
            print(f"Error analyzing {resume_file.name}: {str(e)}")
    
    print("\n\n=== Interactive Chat Mode ===")
    print("You can now ask general resume or career questions.")
    print("This chat does not retain the analyzed resumes or job description.")
    print("Type 'exit' to quit.\n")
    
    # Interactive chat mode
    userRequest = ""
    while userRequest.lower() != "exit":
        userRequest = input("You: ")
        if userRequest.lower() == "exit":
            break
        response = client.chat.completions.create(
            model="ai/gemma3:latest",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant specializing in resume analysis and career advice."},
                {"role": "user", "content": userRequest}
            ],
        )
        print("AI: " + response.choices[0].message.content)

if __name__ == "__main__":
    main()
