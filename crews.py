from crewai import Crew, Process, Task

from agents import make_coder, make_researcher, make_reviewer, make_writer


def research_crew(prompt: str) -> Crew:
    researcher = make_researcher()
    task = Task(
        description=f"Research the following and gather key facts and insights:\n\n{prompt}",
        expected_output="A detailed summary of findings with key points and analysis.",
        agent=researcher,
    )
    return Crew(agents=[researcher], tasks=[task], process=Process.sequential, verbose=True)


def write_crew(prompt: str, research_output: str) -> Crew:
    writer = make_writer()
    task = Task(
        description=(
            f"Using the research below, produce a clear and well-structured response "
            f"to the original request.\n\nRequest: {prompt}\n\nResearch:\n{research_output}"
        ),
        expected_output="A polished, well-written response addressing the request.",
        agent=writer,
    )
    return Crew(agents=[writer], tasks=[task], process=Process.sequential, verbose=True)


def code_crew(prompt: str, research_output: str) -> Crew:
    coder = make_coder()
    task = Task(
        description=(
            f"If the request involves code, write a clean implementation with a brief explanation. "
            f"If no code is needed, respond with 'N/A'.\n\nRequest: {prompt}\n\nResearch:\n{research_output}"
        ),
        expected_output="Working code with a short explanation, or 'N/A' if no code is needed.",
        agent=coder,
    )
    return Crew(agents=[coder], tasks=[task], process=Process.sequential, verbose=True)


def review_crew(prompt: str, write_output: str, code_output: str) -> Crew:
    reviewer = make_reviewer()
    task = Task(
        description=(
            f"Review and combine the outputs below into a single high-quality final response.\n\n"
            f"Original request: {prompt}\n\n"
            f"Written response:\n{write_output}\n\n"
            f"Code output:\n{code_output}"
        ),
        expected_output="A complete, accurate, and well-presented final answer.",
        agent=reviewer,
    )
    return Crew(agents=[reviewer], tasks=[task], process=Process.sequential, verbose=True)
