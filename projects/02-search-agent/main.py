from typing import List

from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="Thr agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generate the answer"
    )


llm = ChatOpenAI(model="gpt-5")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details?"
            )
        }
    )
    structured = result.get("structured_response", result) if isinstance(result, dict) else result
    if isinstance(structured, AgentResponse):
        answer = structured.answer
        sources = structured.sources
    elif isinstance(structured, dict):
        answer = structured.get("answer", "")
        sources = [
            Source.model_validate(source) if not isinstance(source, Source) else source
            for source in structured.get("sources", [])
        ]
    else:
        answer = str(structured)
        sources = []

    print("\nAI Engineer roles:\n")
    print(answer.strip() or "No answer returned by the agent.")

    if sources:
        print("\nSources:")
        for idx, source in enumerate(sources, start=1):
            print(f"{idx}. {source.url}")


if __name__ == "__main__":
    main()
