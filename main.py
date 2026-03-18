import os
import sys

from dotenv import load_dotenv

load_dotenv()

from crewai import LLM

from agents import make_agents
from crew import build_crew
from tasks import make_tasks


def run(prompt: str) -> str:
    llm = LLM(
        model=f"openai/{os.environ.get('OPENAI_MODEL', 'gpt-4o')}",
        api_key=os.environ["OPENAI_API_KEY"],
    )

    agents = make_agents(llm)
    researcher, writer, coder, reviewer = agents
    tasks = make_tasks(prompt, researcher, writer, coder, reviewer)
    crew = build_crew(prompt, agents, tasks)

    result = crew.kickoff()
    return str(result)


if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or "Explain what CrewAI is and show a simple example."
    print(run(prompt))
