from langchain_huggingface import HuggingFaceEmbeddings

#receive the chunks
def convertTovector(chunks):
    #select the embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    texts = [chunk.page_content for chunk in chunks]

    #perform the embedding
    vector = embeddings.embed_documents(texts)

    return vector
