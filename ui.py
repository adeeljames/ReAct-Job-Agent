import streamlit as st
import agent
import os

# Page Config
st.set_page_config(
    page_title="AI Cover Letter Generator",
    page_icon="✍️",
    layout="wide"
)

# Custom CSS for a premium feel
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
        border: none;
    }
    .job-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #1a1c24;
        margin-bottom: 20px;
        border: 1px solid #30363d;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 AI Cover Letter Generator")
st.markdown("Generate professional, human-like cover letters in seconds.")

# Sidebar for configuration
with st.sidebar:
    st.header("Search Settings")
    keyword = st.text_input("Job Keyword", value="Data Analyst")
    limit = st.slider("Number of Jobs", 1, 10, 5)
    
    st.divider()
    st.header("My Resume")
    agent.my_resume = st.text_area("Update your skills/experience", value=agent.my_resume, height=200)

if st.button("Search Jobs"):
    with st.spinner("Fetching jobs..."):
        try:
            jobs = agent.fetch_jobs(keyword, limit)
            st.session_state['jobs'] = jobs
            st.success(f"Found {len(jobs)} jobs!")
        except Exception as e:
            st.error(f"Error fetching jobs: {e}")

if 'jobs' in st.session_state:
    for i, job in enumerate(st.session_state['jobs']):
        with st.container():
            st.markdown(f"""
            <div class="job-card">
                <h3>{job['title']}</h3>
                <p><b>Company:</b> {job['company_name']} | <b>Category:</b> {job['category']}</p>
                <p><a href="{job['url']}" target="_blank">View Job Posting</a></p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Generate Cover Letter for {job['company_name']}", key=f"btn_{i}"):
                with st.spinner("Writing cover letter..."):
                    cleaned_desc = agent.clean_html(job['description'])
                    try:
                        cover_letter = agent.generate_cover_letter(
                            job['title'], 
                            job['company_name'], 
                            cleaned_desc
                        )
                        st.text_area("Generated Cover Letter", value=cover_letter, height=400, key=f"text_{i}")
                        
                        # Download button
                        st.download_button(
                            label="Download Cover Letter",
                            data=cover_letter,
                            file_name=f"cover_letter_{job['company_name'].replace(' ', '_')}.txt",
                            mime="text/plain",
                            key=f"dl_{i}"
                        )
                    except Exception as e:
                        st.error(f"Error: {e}")
            st.divider()
