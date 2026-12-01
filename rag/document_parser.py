from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from fastapi import UploadFile
from pathlib import Path
import tempfile

class DocumentParser:
    #when the fast pain calls the class this method saves the file from the api stores in self
    def __init__(self, file: UploadFile):
        self.file = file
        #this line uses to extract the suffix (.pdf or .doc ) 
        # basing on this suffix we select the specific loader to load the file
        #path used to extract suffix from the filename
        self.file_extension = Path(file.filename).suffix.lower()

    

    async def get_doc_resume(self) -> str:
        #read the file
        content = await self.file.read()

        #we are using tempfile because 
        #the loader need the path to process it to the document
        #we save in this temp file and its path to the pdfloader
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=self.file_extension
        ) as tmp:
            #saving the read content into the temp file
            tmp.write(content)

            #temp file path looks like this 
            # C:\Users\...\AppData\Local\Temp\tmpabc123.pdf
            tmp_path=tmp.name

            #calling the pdf loader function
            loader = PyPDFLoader(tmp_path)
            docs = await loader.aload()

        
        return docs



        


        



    