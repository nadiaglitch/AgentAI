import os
from datetime import datetime
from pydantic import BaseModel, Field
from ddgs.http_client import HttpClient
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import StructuredTool

OUTPUT_DIR = "outputs"

# Fix ddgs/primp version mismatch: restrict to profiles primp actually supports
HttpClient._impersonates = (
    "chrome_144", "chrome_145",
    "edge_144", "edge_145",
    "safari_18.5", "safari_26",
    "firefox_140", "firefox_146",
)
search_tool = DuckDuckGoSearchRun()


class SaveInput(BaseModel):
    topic: str = Field(description="The topic of the research")
    summary: str = Field(description="The summary of the research")
    sources: list[str] = Field(description="List of sources used")
    tools_used: list[str] = Field(description="List of tools used")


def save_to_md(topic: str, summary: str, sources: list[str], tools_used: list[str]):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(OUTPUT_DIR, f"{file_timestamp}.md")
    sources_fmt = "\n".join(f"- {s}" for s in sources)
    tools_fmt = ", ".join(tools_used)
    formatted_text = (
        f"# {topic}\n\n"
        f"*Generated: {timestamp}*\n\n"
        f"## Summary\n\n"
        f"{summary}\n\n"
        f"## Sources\n\n"
        f"{sources_fmt}\n\n"
        f"## Tools Used\n\n"
        f"{tools_fmt}\n"
    )

    with open(filename, "w", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"


save_tool = StructuredTool.from_function(
    func=save_to_md,
    name="save_text_to_file",
    description="Saves research response to a markdown file.",
    args_schema=SaveInput,
)
