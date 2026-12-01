
def relevant_text(vector_store,jd):
    searching=vector_store.similarity_search(jd)

    text=[]

    for doc in searching:
        text.append(doc.page_content)

    return text

