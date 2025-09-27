from crewai import Agent,Task,Crew,Process,LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
import os


load_dotenv()

os.environ["SERPER_API_KEY"] = os.getenv("SERPER_API_KEY")
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

#llm=LLM(model="ollama/deepseek-r1:14b", base_url="http://localhost:11434")
#llm=LLM(model="ollama/deepseek-r1:14b",api_base="http://localhost:11434")


llm=LLM(model="ollama/qwen3:latest",base_url="http://localhost:11434")
#llm=LLM(model="ollama/mistral:latest",api_base="http://localhost:11434")


joker = Agent(
    role = "Knock Knock Jokes Creator",
    goal = """Create 5 Knock knock jokes""",
    backstory="Driven by curiosity, you explore and share the latest knock knock jokes",
    tools=[SerperDevTool()],
    llm=llm
)

joker_task = Task(
    description="Create 5 Knock knock Jokes",
    expected_output="A bulleted list of 5 knock knock jokes",
    agent=joker
)

def main():
    crew = Crew(agents=[joker],
        tasks=[joker_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()
    print(result);


if __name__ == "__main__":
    main()
    
