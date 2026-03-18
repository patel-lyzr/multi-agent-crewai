from crewai import Agent


def make_agents(llm):
    researcher = Agent(
        role="Researcher",
        goal="Find accurate, thorough information on the given topic",
        backstory=(
            "You are an expert researcher with a talent for finding relevant "
            "facts, summarizing complex topics, and presenting clear analysis."
        ),
        llm=llm,
        verbose=True,
    )

    writer = Agent(
        role="Writer",
        goal="Produce clear, engaging, well-structured written content",
        backstory=(
            "You are a skilled writer and editor who transforms raw information "
            "into polished, readable prose tailored to the audience."
        ),
        llm=llm,
        verbose=True,
    )

    coder = Agent(
        role="Software Engineer",
        goal="Write clean, correct, and well-explained code",
        backstory=(
            "You are a senior software engineer who writes production-quality code "
            "with clear explanations. You prefer Python unless told otherwise."
        ),
        llm=llm,
        verbose=True,
    )

    reviewer = Agent(
        role="Reviewer",
        goal="Review and improve the output from other agents",
        backstory=(
            "You are a meticulous reviewer who checks for accuracy, clarity, "
            "completeness, and quality, then provides a polished final response."
        ),
        llm=llm,
        verbose=True,
    )

    return researcher, writer, coder, reviewer
