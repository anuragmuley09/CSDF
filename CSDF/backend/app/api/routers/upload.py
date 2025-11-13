from fastapi import APIRouter, UploadFile, File
from fastapi import HTTPException

from ...models.schemas import UploadResponse
from ...services.audio_storage import save_upload

router = APIRouter(tags=["upload"]) 


@router.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
	try:
		file_id, path, size = save_upload(file)
	except HTTPException as e:
		raise e
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"Upload failed: {e}")

	return UploadResponse(
		file_id=file_id,
		filename=path.name,
		content_type=file.content_type or "application/octet-stream",
		size_bytes=size,
	)