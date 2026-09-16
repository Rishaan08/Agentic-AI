from crewai_tools import YoutubeChannelSearchTool
from crewai_tools.rag.data_types import DataType
from crewai_tools.tools.rag.rag_tool import RagTool


class FixedYoutubeChannelSearchTool(YoutubeChannelSearchTool):
    def add(self, channel_url: str) -> None:
        if channel_url.startswith("@"):
            channel_url = f"https://www.youtube.com/{channel_url}"

        # Bypass CrewAI's broken handle-to-URL conversion
        RagTool.add(self, channel_url, data_type=DataType.YOUTUBE_CHANNEL)


tool = FixedYoutubeChannelSearchTool(
    youtube_channel_handle="https://www.youtube.com/channel/UCNU_lfiiWBdtULKOw6X0Dig",
    config={
        "embedding_model": {
            "provider": "ollama",
            "config": {
                "model_name": "bge-m3:latest",
                "url": "http://localhost:11434/api/embeddings",
            },
        },
    },
)