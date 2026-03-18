from crewai import Task


def make_tasks(prompt: str, researcher, writer, coder, reviewer):
    research_task = Task(
        description=f"Research the following and gather key facts and insights:\n\n{prompt}",
        expected_output="A detailed summary of findings with key points and analysis.",
        agent=researcher,
    )

    write_task = Task(
        description=(
            "Using the research findings, produce a clear and well-structured response "
            f"to the original request:\n\n{prompt}"
        ),
        expected_output="A polished, well-written response addressing the request.",
        agent=writer,
        context=[research_task],
    )

    code_task = Task(
        description=(
            "If the request involves code, write a clean implementation with a brief explanation. "
            f"Original request:\n\n{prompt}"
        ),
        expected_output="Working code with a short explanation, or 'N/A' if no code is needed.",
        agent=coder,
        context=[research_task],
    )

    review_task = Task(
        description=(
            "Review all outputs from the researcher, writer, and coder. "
            "Combine and refine them into a single, high-quality final response."
        ),
        expected_output="A complete, accurate, and well-presented final answer.",
        agent=reviewer,
        context=[research_task, write_task, code_task],
    )

    return [research_task, write_task, code_task, review_task]
