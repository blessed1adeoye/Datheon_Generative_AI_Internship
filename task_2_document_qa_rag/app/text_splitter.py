
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):
    """Split loaded documents into overlapping text chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []

    for document in documents:
        document_chunks = splitter.split_text(
            document["content"]
        )

        for index, chunk in enumerate(document_chunks):
            chunks.append({
                "content": chunk,
                "source": document["source"],
                "chunk_id": index,
            })

    return chunks
