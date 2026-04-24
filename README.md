# ReAct Job Agent

An AI-powered job assistant that fetches remote job listings and generates personalized, human-like cover letters using LLMs via the Groq API.

## Features

- Fetches remote jobs from the [Remotive API](https://remotive.com/api/remote-jobs)
- Generates tailored cover letters (200-250 words) using `llama-3.3-70b-versatile`
- Interactive Streamlit UI for searching jobs and generating/downloading cover letters
- Clean HTML parsing for readable job descriptions

## Project Structure

```
.
├── agent.py          # Core agent logic: fetch jobs, generate cover letters
├── ui.py             # Streamlit web interface
├── .env              # API keys (not committed)
├── .env.example      # Example environment file
└── .venv/            # Python virtual environment
```

## Setup

1. Clone the repository
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install groq python-dotenv requests streamlit
   ```
3. Copy `.env.example` to `.env` and add your Groq API key:
   ```bash
   cp .env.example .env
   ```
4. Run the Streamlit app:
   ```bash
   streamlit run ui.py
   ```

## Usage

### CLI Mode
Run the agent directly to generate cover letters from the terminal:
```bash
python agent.py
```

### Web UI
Launch the interactive Streamlit interface:
```bash
streamlit run ui.py
```

## Requirements

- Python 3.8+
- Groq API key ([Get one here](https://console.groq.com/keys))
- Internet connection for job fetching

---

Made with love by [@muhammadadeelai](https://github.com/adeeljames)
