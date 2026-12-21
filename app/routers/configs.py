from fastapi import APIRouter, File, HTTPException, UploadFile
from app.services.parser import summarize_config

router = APIRouter(prefix="/configs", tags=["configs"])
MAX_UPLOAD_BYTES = 5 * 1024 * 1024

@router.post("/analyze")
async def analyze_config(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith((".cfg", ".txt")):
        raise HTTPException(status_code=400, detail="Upload a .cfg or .txt file")
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds 5 MiB limit")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be UTF-8 text")
    return {"filename": file.filename, "summary": summarize_config(text), "findings": [], "note": "Parser and audit rules are not yet implemented."}
