from crewai import Agent, LLM
from tools import tool 
from dotenv import load_dotenv
load_dotenv()  
import os


llm = LLM(
    model="ollama/llama3.1:8b",
    base_url="http://localhost:11434"
)
 
# Create a senior blog content researcher
blog_researcher = Agent(
    role = 'Blog Researcher from YouTube videos',
    goal = 'Get the relevant video content for the topic {topic} from YouTube channel',
    verbose = True,
    memory = True,
    backstory = (
        "Expert in understanding videos in AI Data Science, Machine Learning and GENAI"
    ),
    tools = [tool],
    llm = llm,
    allow_delegation = True
)

# Create a senior blog writer agent with YT tools
blog_writer = Agent(
    role = 'Blog Writer from YouTube videos',
    goal = 'Write a comprehensive blog post on the topic {topic}',
    verbose = True,
    memory = True,
    backstory = (
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in accessible manner"
    ),
    tools = [tool],
    llm = llm,
    allow_delegation = False
)