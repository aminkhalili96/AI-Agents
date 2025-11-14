import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore

load_dotenv()


if __name__ == "__main__":
    print(" Retrieving...")

    embeddings = OpenAIEmbeddings()
    llm = ChatOpenAI()

    query = "what is Pinecone in machine learning?"
    chain = PromptTemplate.from_template(template=query) | llm
    # result = chain.invoke(input={})
    # print(result.content)

    vectorstore = PineconeVectorStore(
        index_name=os.environ["INDEX_NAME"], embedding=embeddings
    )

    retrieval_qa_chat_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Use the following context to answer the user's question. "
                "If you cannot find the answer, say you don't know.\n\n{context}",
            ),
            ("human", "{input}"),
        ]
    )
    retriever = vectorstore.as_retriever()

    def _format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    retrieval_inputs = RunnableParallel(
        {
            "input": RunnableLambda(lambda x: x),
            "context": retriever | RunnableLambda(_format_docs),
        }
    )
    retrieval_chain = (
        retrieval_inputs
        | retrieval_qa_chat_prompt
        | llm
        | StrOutputParser()
    )

    result = retrieval_chain.invoke(query)

    print(result)
