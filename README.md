# Python AI Research Agent

A Python AI research assistant built with **LangChain** and **Google Gemini** (`langchain-google-genai`). It takes a topic from the terminal, searches **Wikipedia** and **DuckDuckGo**, returns a structured response (`topic`, `summary`, `sources`, `tool_used`), and saves cleanly formatted, line-wrapped notes to `research_output.txt`.(you need to ask the agent to save your research (for example: *"Alan Turing, save structured research data to a text file"*) to trigger the file-saving tool automatically.

## Features

- **Structured Output:** Uses Pydantic (`ResearchResponse`) and `PydanticOutputParser` for consistent JSON output.
- **Web Search (`search`):** Searches the web using DuckDuckGo (`DuckDuckGoSearchRun`).
- **Wikipedia (`wikipedia`):** Fetches encyclopedic summaries via `WikipediaQueryRun`.
- **Formatted File Saver (`save_text_to_file`):** Appends timestamped, line-wrapped research results (supporting both plain text and structured JSON) to `research_output.txt`.

## Project Structure

- `main.py` — Agent setup, prompt, and terminal entry point
- `tools.py` — Custom tools (DuckDuckGo search, Wikipedia, file saver)
- `requirements.txt` — Python dependencies
- `.env.example` — Local API key file
