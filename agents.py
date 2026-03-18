import os

from crewai import Agent, LLM


def get_llm() -> LLM:
    return LLM(
        model=f"openai/{os.environ.get('OPENAI_MODEL', 'gpt-4o')}",
        api_key=os.environ["OPENAI_API_KEY"],
    )


def make_researcher() -> Agent:
    return Agent(
        role="Researcher",
        goal="Find accurate, thorough information on the given topic",
        backstory=(
            "You are an expert researcher with a talent for finding relevant "
            "facts, summarizing complex topics, and presenting clear analysis."
        ),
        llm=get_llm(),
        verbose=True,
    )


def make_writer() -> Agent:
    return Agent(
        role="Writer",
        goal="Produce clear, engaging, well-structured written content",
        backstory=(
            "You are a skilled writer and editor who transforms raw information "
            "into polished, readable prose tailored to the audience."
        ),
        llm=get_llm(),
        verbose=True,
    )


def make_coder() -> Agent:
    return Agent(
        role="Software Engineer",
        goal="Write clean, correct, and well-explained code",
        backstory=(
            "You are a senior software engineer who writes production-quality code "
            "with clear explanations. You prefer Python unless told otherwise."
        ),
        llm=get_llm(),
        verbose=True,
    )


def make_reviewer() -> Agent:
    return Agent(
        role="Reviewer",
        goal="Review and improve the output from other agents",
        backstory=(
            "You are a meticulous reviewer who checks for accuracy, clarity, "
            "completeness, and quality, then provides a polished final response."
        ),
        llm=get_llm(),
        verbose=True,
    )
