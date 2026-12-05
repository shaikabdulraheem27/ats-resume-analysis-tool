from dotenv import load_dotenv

load_dotenv()
from fastapi import FastAPI, UploadFile, File,Form,HTTPException
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware

from rag.document_parser import DocumentParser
from rag.text_splitter import split_resume
from rag.vector_store import create_vector_store
from rag.retrievar import relevant_text
from rag.llm import analyze_resume



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://ats-resume-analysis-tool-static.onrender.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#endpoint
@app.get("/")
def home():
    return {"message": "Resume Analyzer Backend is running!"}


@app.post("/upload")
async def upload_resume(
    #to extract the file from the endpoint
    file: UploadFile = File(...),
    #to get the value from the formdata
    jd: str =Form(...)
    ):

    #input validation to check user sends pdf otherwise raise error (bad request)
    if Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail = "only pdfs are allowed"
        )

    #input validation to check user sends empty file
    resume_content = await file.read()

    if not resume_content:
        raise HTTPException(
            status_code= 400,
            detail= " recieved document is empty"
        )
    
    await file.seek(0)

    #input validation to handle error if user sends empty jd
    if not jd.strip():
        raise HTTPException(
            status_code=400,
            detail= "recieved job description is empty"
        )


    #call the document parser class
    parser = DocumentParser(file)

    #call the text and extract the text
    resume_doc= await parser.get_doc_resume()

    #splitting the text into chunks
    chunks_resume= split_resume(resume_doc)

    #converting and storing the vectors
    storing_vectors_chunks=create_vector_store(chunks_resume)

    #retrieving the relevant text from the jd
    jd_relevant_text=relevant_text(storing_vectors_chunks,jd)

    #analyze resume using llm
    output= analyze_resume(jd,jd_relevant_text)



    return{
        "ats_resume_score":output
       
    }


    

