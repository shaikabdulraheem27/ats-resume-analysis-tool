from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_resume(chunks):
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    split=splitter.split_documents(chunks)

    return split

