

# AI YouTube Video Analyzer

An AI-powered YouTube video analysis application built using Agno, Groq, and Streamlit.

## Features

- Analyze YouTube videos using AI.
- Generate structured video summaries.
- Identify important topics and key insights.
- Explain technical concepts discussed in videos.
- Highlight important lessons and conclusions.
- Present analysis in a clean Streamlit interface.

## Tech Stack

- Python
- Agno
- Groq LLM
- YouTubeTools
- Streamlit

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   cd YouTube-Analyzer
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file and add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

4. Run the application:

   ```bash
   streamlit run ui.py
   ```

## Project Structure

```text
YouTube-Analyzer/
├── ui.py
├── youtube_analyzer.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Configuration

Get your API key from the [Groq Developer Console](https://console.groq.com/keys).

Never upload your actual API key or `.env` file to GitHub.

## Author

Koushik