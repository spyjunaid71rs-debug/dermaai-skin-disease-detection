from langchain_huggingface import (
    HuggingFaceEmbeddings
)

from langchain_chroma import (
    Chroma
)

from langchain_groq import (
    ChatGroq
)

from config import (
    CHROMA_PATH
)

embedding = (
    HuggingFaceEmbeddings(
        model_name=
        "sentence-transformers/all-MiniLM-L6-v2"
    )
)

db = Chroma(
    persist_directory=
    CHROMA_PATH,

    embedding_function=
    embedding
)

llm = ChatGroq(
    model_name=
    "llama-3.1-8b-instant"
)


def get_answer(
    disease,
    question,
    prompt_template
):

    retriever = (
        db.as_retriever(
            search_kwargs={
                "k":3,
                "filter":{
                    "disease":
                    disease
                }
            }
        )
    )

    docs = retriever.invoke(
        question
    )

    context = "\n\n".join([
        doc.page_content[:500]
        for doc in docs
    ])

    prompt = (
        prompt_template
        .format(
            disease=disease,
            context=context,
            question=question
        )
    )

    response = llm.invoke(
        prompt
    )

    return response.content
