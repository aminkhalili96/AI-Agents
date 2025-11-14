import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import OpenAI, OpenAIEmbeddings
from langchain_text_splitters import CharacterTextSplitter

load_dotenv()


if __name__ == "__main__":
    print("hi")
    pdf_path = "react.pdf"
    loader = PyPDFLoader(file_path=pdf_path)
    documents = loader.load()
    text_splitter = CharacterTextSplitter(
        chunk_size=1000, chunk_overlap=30, separator="\n"
    )
    docs = text_splitter.split_documents(documents=documents)

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index_react")

    new_vectorstore = FAISS.load_local(
        "faiss_index_react", embeddings, allow_dangerous_deserialization=True
    )

    retrieval_qa_chat_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Use the provided context snippets to answer the user's question. "
                "If you are unsure, say you don't know.\n\n{context}",
            ),
            ("human", "{input}"),
        ]
    )
    retriever = new_vectorstore.as_retriever()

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
        | OpenAI()
        | StrOutputParser()
    )

    res = retrieval_chain.invoke("Give me the gist of ReAct in 3 sentences")
    print(res)
