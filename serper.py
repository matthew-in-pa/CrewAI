from crewai_tools import SerperDevTool
import os
from dotenv import load_dotenv

load_dotenv()

#tool = SerperDevTool(
#    search_url="https://google.serper.dev/scholar",
#    n_results=2,
#)

tool = SerperDevTool(
    country="fr",
    locale="fr",
    location="Paris, Paris, Ile-de-France, France",
    n_results=2,
)

print(tool.run(search_query="AutoGen"))

