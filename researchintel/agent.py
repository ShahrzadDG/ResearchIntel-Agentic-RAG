from langchain_classic.agents import create_react_agent, AgentExecutor
from .prompts import REACT
from .citations import check_citations
import json

class ResearchAgent:
    def __init__(self, llm, tools, memory, settings):
        self.memory = memory
        self.executor = AgentExecutor(agent=create_react_agent(llm, tools, REACT), tools=tools,
                                      verbose=False, handle_parsing_errors=True,
                                      max_iterations=settings.max_iterations,
                                      return_intermediate_steps=True)

    def ask(self, question):
        result = self.executor.invoke({
            "input": question,
            "chat_history": self.memory.conversation(),
            "inventory": self.memory.inventory()
        })

        answer = result["output"]

        citations = check_citations(
            answer,
            self.memory.evidence
        )

        extractions = []

        for action, observation in result["intermediate_steps"]:

            if action.tool == "extract_information":
                try:
                    extractions.append({
                        "paper_id": action.tool_input,
                        "extraction": json.loads(observation)
                    })
                except (json.JSONDecodeError, TypeError):
                    continue

        self.memory.remember(question, answer)

        return {
            "answer": answer,
            "citations": citations,
            "tools": [
                action.tool
                for action, _ in result["intermediate_steps"]
            ],
            "extractions": extractions
        }
