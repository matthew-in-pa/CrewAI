from crewai import Agent,Task,Crew,Process,LLM
from crewai_tools import SerperDevTool
import os

#llm=LLM(model="ollama/deepseek-r1:14b", base_url="http://localhost:11434")
llm=LLM(model="ollama/deepseek-r1:14b",api_base="http://localhost:11434")

researcher = Agent(
    role = "{topic} Senior Researcher",
    goal = """Uncover groundbreaking technologies in {topic} for the year 2025""",
    backstory="Driven by curiosity, you explore and share the latest innovations",
    tools=[SerperDevTool()],
    llm=llm
)

researcher_task = Task(
    description="Identify the nex big trend in {topic} with pros and cons",
    expected_output="A 3 paragraph report on emerging {topic} technologies",
    agent=researcher
)

def main():
    crew = Crew(agents=[researcher],
        tasks=[researcher_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff(inputs={'topic': 'Robotic Process Automation'})
    print(result);


if __name__ == "__main__":
    main()
    
