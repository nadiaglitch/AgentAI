from datetime import datetime
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import Tool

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
