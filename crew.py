from crewai import Crew, Process


def build_crew(prompt: str, agents: tuple, tasks: list) -> Crew:
    researcher, writer, coder, reviewer = agents
    return Crew(
        agents=[researcher, writer, coder, reviewer],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )
