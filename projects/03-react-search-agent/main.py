from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from schemas import AgentResponse, Source

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4o")


agent = create_agent(
    model=llm,
    tools=tools,
    response_format=AgentResponse,
)


def main():
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details",
                }
            ]
        }
    )
    structured = (
        result.get("structured_response", result) if isinstance(result, dict) else result
    )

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
