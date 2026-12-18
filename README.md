**Python AI Research Agent**
A Python AI research assistant built with LangChain and Google Gemini (langchain-google-genai). 
It accepts a research topic from the terminal, searches Wikipedia and DuckDuckGo, returns a structured Pydantic response (topic, summary, sources, tool_used), and can save research results to a text file (research_output.txt).

**Features**
Structured Output: Uses Pydantic (ResearchResponse) and PydanticOutputParser to return consistent JSON-formatted research summaries.
Web Search Tool (search): Searches the web using DuckDuckGo (DuckDuckGoSearchRun).
Wikipedia Tool (wikipedia): Fetches encyclopedic summaries via WikipediaQueryRun.
Save to File Tool (save_text_to_file): Appends timestamped research output to research_output.txt.

**Project Structure**
├── main.py              # Agent setup, prompt, and CLI entry point
├── tools.py             # Custom tools (DuckDuckGo search, Wikipedia, file saver)
├── requirements.txt     # Python dependencies
└── .env.example         # Local environment variables (that have the API keys)

