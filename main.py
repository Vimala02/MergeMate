from fastapi import FastAPI,UploadFile,File,HTTPException
from fastapi.responses import FileResponse
from typing import List
from PyPDF2 import PdfMerger,PdfReader
import os

app = FastAPI()


@app.post("/merge-pdf/")
async def merge_pdfs(files:List[UploadFile] = File(...)):

    if not files:
        raise HTTPException(
            status_code=400,
            detail="No files uploaded"
        )


    if len(files) < 2:
        raise HTTPException(status_code=400, detail="Upload atleast 2 pdf")
    
    merger = PdfMerger()
    temp_files = []

    try:
        for pdf in files:
            contents = await pdf.read()
            temp_path = pdf.filename

            with open(pdf.filename,"wb") as f:
                f.write(contents)

            reader = PdfReader(temp_path)
            if reader.is_encrypted:
                try:
                    reader.decrypt("")
                except:
                    raise HTTPException(
                        status_code=400,
                        detail=f"{pdf.filename} is password protected"
                    )
            merger.append(reader)
            temp_files.append(temp_path)

        output_file = "merged.pdf"
        merger.write(output_file)
            
        #return{"message":"pdf is merged successfully","file": output_file}
        return FileResponse(
            path=output_file,
            media_type="pdf_application",
            filename="merged.pdf"
        )

    finally:
        
        merger.close()
        for f in temp_files:
            if os.path.exists(f):
                os.remove(f)
            






         
         



