from pydantic import BaseModel
from agents import Agent
from model_config import groq_model

HOW_MANY_SEARCHES = 3

INSTRUCTIONS = f"You are a helpful research assistant. Given a query, come up with a set of web searches \
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for."

class WebSearchPlan(BaseModel):
    queries: list[str]
    """The list of search terms to query for."""
    reasons: list[str]
    """The reasoning for each search, in the same order as queries."""

planner_agent = Agent(
    name="Planner Agent",
    instructions=INSTRUCTIONS,
    model=groq_model
)