from fastapi import APIRouter, File, UploadFile
from fastapi.responses import StreamingResponse
from starlette.exceptions import HTTPException
from PIL import Image
import io
from typing import List
import zipfile

router = APIRouter()

@router.post("/convert_to_webp", tags=["Image Tools"])
async def convert_to_webp(files: list[UploadFile] = File(...)):
    zip_buffer = io.BytesIO()

    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        for file in files:
            if file.filename.endswith(('.png', '.jpg', '.jpeg', '.JPEG', '.PNG', '.JPG')):
                try:
                    contents = await file.read()
                    image = Image.open(io.BytesIO(contents))
                    
                    if image.mode in ('RGBA', 'LA', 'P'):
                        image = image.convert('RGB')
                    
                    # Guardar en memoria
                    output = io.BytesIO()
                    image.save(output, 'webp', optimize=True, quality=85)
                    
                    # Añadir al ZIP
                    base_name = file.filename.rsplit('.', 1)[0]
                    zip_file.writestr(f"{base_name}.webp", output.getvalue())
                    
                except Exception as e:
                    raise HTTPException(status_code=400, detail=f"Error processing {file.filename}: {str(e)}")
    
    zip_buffer.seek(0)
    return StreamingResponse(
        zip_buffer,
        media_type="application/zip",
        headers={"Content-Disposition": "attachment; filename=converted_images.zip"}
    )
