from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper, WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime
import json
import textwrap


def _format_research_body(data: str, width: int = 80) -> str:
    """Format JSON or plain-text research data into wrapped, multi-line text."""
    cleaned = data.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()

    try:
        parsed = json.loads(cleaned)
    except (json.JSONDecodeError, TypeError):
        parsed = None

    if isinstance(parsed, dict):
        lines = []
        for key, value in parsed.items():
            label = key.replace("_", " ").title()
            if isinstance(value, list):
                lines.append(f"{label}:")
                for item in value:
                    lines.append(f"  - {item}")
            else:
                wrapped = textwrap.fill(str(value), width=width, subsequent_indent="  ")
                lines.append(f"{label}: {wrapped}")
        return "\n".join(lines)

    paragraphs = [
        textwrap.fill(line, width=width) if line.strip() else ""
        for line in data.splitlines()
    ]
    return "\n".join(paragraphs)


def save_to_txt(data: str, filename: str = "research_output.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = _format_research_body(data)
    formatted_text = (
        f"========================================\n"
        f"Research Output\n"
        f"Timestamp: {timestamp}\n"
        f"========================================\n\n"
        f"{body}\n\n"
    )

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"

save_tool = Tool(
    name = "save_text_to_file",
    func = save_to_txt,
    description = "Save structured research data to a text file."

)



search = DuckDuckGoSearchRun(api_wrapper=DuckDuckGoSearchAPIWrapper(region="us-en"))
search_tool = Tool(
    name = "search", 
    func = search.run,
    description = "Search the web for information"
)
api_wrapper = WikipediaAPIWrapper(top_k_results=5, doc_content_chars_max = 2000)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)


