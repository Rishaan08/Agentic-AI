from agents import function_tool, Agent
from duckduckgo_search import DDGS
from model_config import groq_model

@function_tool
def web_search(query: str) -> str:
    """Search the web for current information on a given query."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
    return "\n\n".join([f"{r['title']}\n{r['body']}\n{r['href']}" for r in results])

INSTRUCTIONS = "You are a research assistant. Given a search term, you search the web for that term and \
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 \
words. Capture the main points. Write succintly, no need to have complete sentences or good \
grammar. This will be consumed by someone synthesizing a report, so it's vital you capture the \
essence and ignore any fluff. Do not include any additional commentary other than the summary itself."

search_agent = Agent(
    name="Search Agent",
    instructions=INSTRUCTIONS,
    tools=[web_search],
    model=groq_model,
)