import os
from datetime import datetime
from ddgs.http_client import HttpClient
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import Tool

OUTPUT_DIR = "outputs"

# Fix ddgs/primp version mismatch: restrict to profiles primp actually supports
HttpClient._impersonates = (
    "chrome_144", "chrome_145",
    "edge_144", "edge_145",
    "safari_18.5", "safari_26",
    "firefox_140", "firefox_146",
)
search_tool = DuckDuckGoSearchRun()


def save_to_md(data):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(OUTPUT_DIR, f"{file_timestamp}.md")
    sources = "\n".join(f"- {s}" for s in data.sources)
    tools = ", ".join(data.tools_used)
    formatted_text = (
        f"# {data.topic}\n\n"
        f"*Generated: {timestamp}*\n\n"
        f"## Summary\n\n"
        f"{data.summary}\n\n"
        f"## Sources\n\n"
        f"{sources}\n\n"
        f"## Tools Used\n\n"
        f"{tools}\n"
    )

    with open(filename, "w", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"


save_tool = Tool(
    name="save_text_to_file",
    func=lambda data: save_to_md(data),
    description="Saves response to a markdown file.",
)
