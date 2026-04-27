from fastapi import APIRouter, UploadFile, File, HTTPException
import tempfile
import os
from extractor import extract_youtube_history

router = APIRouter()

@router.post("/extract")
async def extract_history(file: UploadFile = File(...)):
    if not file.filename.endswith(".html"):
        raise HTTPException(status_code=400, detail="Only HTML files accepted")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name
    try:
        result = extract_youtube_history(tmp_path)
        os.unlink(tmp_path)
        if result:
            return {"status": "success", "message": f"Extracted {len(result.get('videos', []))} items"}
        else:
            raise HTTPException(status_code=500, detail="Extraction failed")
    except Exception as e:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise HTTPException(status_code=500, detail=str(e))