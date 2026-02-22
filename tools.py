from datetime import datetime
from ddgs.http_client import HttpClient
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import Tool

# Fix ddgs/primp version mismatch: restrict to profiles primp actually supports
HttpClient._impersonates = (
    "chrome_144", "chrome_145",
    "edge_144", "edge_145",
    "safari_18.5", "safari_26",
    "firefox_140", "firefox_146",
)
search_tool = DuckDuckGoSearchRun()


def save_to_txt(
    data: str,
    filename: str = "research_output.txt",
):
    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
    formatted_text = (
        f"--- Research Output ---\n"
        f"Timestamp: {timestamp}\n\n"
        f"{data}\n\n"
    )

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"


save_tool = Tool(
    name="save_text_to_file",
    func=save_to_txt,
    description="Saves response to a text file.",
)
