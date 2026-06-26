from pydantic import BaseModel
from agents import Agent
from model_config import groq_model

INSTRUCTIONS = (
    "You are a senior researcher tasked with writing a cohesive report for a research query. "
    "You will be provided with the original query, and some initial research done by a research assistant.\n"
    "First write a 2-3 sentence summary of your findings, on its own line starting with 'SUMMARY:'.\n"
    "Then write the full report in markdown format. It should be lengthy and detailed — aim for "
    "5-10 pages of content, at least 1000 words. Start this section with 'REPORT:' on its own line.\n"
    "Finally, list 2-3 follow-up topics worth researching further, each on its own line starting with '- '."
)

class ReportData(BaseModel):
    short_summary: str
    """A short 2-3 sentence summary of the findings."""

    markdown_report: str
    """The final report"""

    follow_up_questions: list[str]
    """Suggested topics to research further"""
    
writer_agent = Agent(
    name="Writer Agent",
    instructions=INSTRUCTIONS,
    model=groq_model
)