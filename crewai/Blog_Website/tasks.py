from crewai import Task
from tools import tool
from agents import blog_researcher, blog_writer

# Research Task
research_task = Task(
    description = (
        "Identify the video {topic}"
        "Get detailed information about the video from YouTube channel."
    ),
    expected_output = 'A comprehensive three paragraphs long report based on the {topic} from the video',
    tools = [tool],
    agent=blog_researcher,
)

# Writing Task
writing_task = Task(
    description = (
        "Get the information from the YouTube channel on the topic {topic}"
    ),
    expected_output = 'Summarize the information from the YouTube channel video on the topic {topic} and create the content for the blog',
    tools = [tool],
    agent=blog_writer,
    async_execution = False,
    output_file = 'new_blog_post.md'
)