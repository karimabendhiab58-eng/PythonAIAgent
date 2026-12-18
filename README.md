# Python AI Research Agent

A Python AI research assistant built with **LangChain** and **Google Gemini** (`langchain-google-genai`). It takes a topic from the terminal, searches **Wikipedia** and **DuckDuckGo**, returns a structured response (`topic`, `summary`, `sources`, `tool_used`), and saves results to `research_output.txt`.

## Features

- **Structured Output:** Uses Pydantic (`ResearchResponse`) and `PydanticOutputParser` for consistent JSON output.
- **Web Search (`search`):** Searches the web using DuckDuckGo (`DuckDuckGoSearchRun`).
- **Wikipedia (`wikipedia`):** Fetches encyclopedic summaries via `WikipediaQueryRun`.
- **File Saver (`save_text_to_file`):** Appends timestamped research results to `research_output.txt`.

## Project Structure

- `main.py` — Agent setup, prompt, and terminal entry point
- `tools.py` — Custom tools (DuckDuckGo search, Wikipedia, file saver)
- `requirements.txt` — Python dependencies
- `.env` — Local API key file (not uploaded to GitHub)
