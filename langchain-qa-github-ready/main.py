"""Small example showing how to use the question-answering chains."""

import os

from langchain.chains.question_answering import load_qa_chain as langchain_load_qa_chain
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI

from question_answering_chains.chain import load_qa_chain


def main():
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "Set OPENAI_API_KEY before running this example. "
            "See the README for instructions."
        )

    documents = [
        Document(
            page_content=(
                "LangChain is a framework for developing applications powered by "
                "language models. It provides components for connecting models "
                "to data sources and workflows."
            )
        ),
        Document(
            page_content=(
                "Question-answering chains combine document content with a question "
                "to produce an answer grounded in the supplied context."
            )
        ),
    ]

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    qa_chain = load_qa_chain(llm, chain_type="stuff")
    result = qa_chain.invoke(
        {"input_documents": documents, "question": "What does LangChain help developers build?"}
    )
    print(result["output_text"])


if __name__ == "__main__":
    main()
