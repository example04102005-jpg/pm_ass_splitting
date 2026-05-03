


import shutil 

import whisper

from fastapi import APIRouter, UploadFile, File




router = APIRouter()
model = whisper.load_model("base")

@router.post('/toText')
async def transcribe(file: UploadFile = File(...)):
    with open("temp.mp3", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = model.transcribe("temp.mp3")
    return {"text": result["text"]}

    






