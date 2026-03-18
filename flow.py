from crewai.flow.flow import Flow, listen, or_, start
from pydantic import BaseModel

from crews import code_crew, research_crew, review_crew, write_crew


class FlowState(BaseModel):
    prompt: str = ""
    research_output: str = ""
    write_output: str = ""
    code_output: str = ""
    final_output: str = ""


class ResearchFlow(Flow[FlowState]):

    @start()
    def research(self):
        result = research_crew(self.state.prompt).kickoff()
        self.state.research_output = str(result)

    @listen(research)
    def write(self):
        result = write_crew(self.state.prompt, self.state.research_output).kickoff()
        self.state.write_output = str(result)

    @listen(research)
    def code(self):
        result = code_crew(self.state.prompt, self.state.research_output).kickoff()
        self.state.code_output = str(result)

    @listen(or_(write, code))
    def review(self):
        result = review_crew(
            self.state.prompt,
            self.state.write_output,
            self.state.code_output,
        ).kickoff()
        self.state.final_output = str(result)
        return self.state.final_output
