import sys

from dotenv import load_dotenv

load_dotenv()

from flow import ResearchFlow  # noqa: E402


def run(prompt: str) -> str:
    flow = ResearchFlow()
    result = flow.kickoff(inputs={"prompt": prompt})
    return str(result)


if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or "Explain what CrewAI Flows are and show a simple example."
    print(run(prompt))
