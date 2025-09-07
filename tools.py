from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool
from datetime import datetime
import os
from langchain.tools import Tool
from datetime import datetime

def saveToText(data: str, filename: str = "research_output.txt") -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = (
        f"--- Research Output ---\n"
        f"Timestamp: {timestamp}\n\n"
        f"{data}\n\n"
    )
    filepath = os.path.abspath(filename)  # ✅ full path
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(formatted_text)
    return f"✅ Data saved successfully to {filepath}"

save_tool = Tool(
    name="save",
    func=saveToText,
    description="Save the research output to a text file"
)

search = DuckDuckGoSearchRun()
search_tool = Tool(
    name="search",
    func=search.run,
    description="Search the web for information",
)

wiki_api = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100)
def wiki_func(query: str) -> str:
    return wiki_api.run(query)   # ✅ safe callable

wiki_tool = Tool(
    name="wikipedia",
    func=wiki_func,
    description="Fetch summaries from Wikipedia"
)

TOOLS = [search_tool, wiki_tool, save_tool]
