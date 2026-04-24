import os
import requests
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

my_resume = """
Name : James Mario
Skills : Ms Excel , Power BI , Automation , Python , SQL
Experience : 5 years as Data Analyst
"""

def fetch_jobs(keyword , limit):
    url = f"https://remotive.com/api/remote-jobs?search={keyword}&limit={limit}"
    response = requests.get(url, timeout=10)
    return response.json()["jobs"]

def clean_html(raw_html):
    """Remove HTML tags and extra whitespace."""
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return ' '.join(cleantext.split())[:5000]

def generate_cover_letter(job_title, company, job_description):
    prompt = f"""
    You are a professional cover letter writer
    Write a compelling cover letter for the following job:
    Job Title: {job_title}
    Company: {company}
    Job Description: {job_description}
    My Resume: {my_resume}
    
    Write a short cover letter (200-250 words). Make it sound human, not robotic.
    """
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": "Write a cover letter for the above job"}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("Fetching Jobs........")

    jobs = fetch_jobs("Ai Engineer", 5)

    print(f"found {len(jobs)} jobs")

    for i, job in enumerate(jobs):
        print(f"Processing Job {i+1}: {job['title']} at {job['company_name']}")
        
        cleaned_description = clean_html(job['description'])
        
        try:
            cover_letter = generate_cover_letter(job['title'], job['company_name'], cleaned_description)
            
            filename = f"cover_letter_{i+1}.txt"
            with open(filename, "w") as f:
                f.write(cover_letter)
            print(f"Cover Letter saved to {filename}")
        except Exception as e:
            print(f"Error generating cover letter for {job['title']}: {e}")
        
        print("-" * 30)