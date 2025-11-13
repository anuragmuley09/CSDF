from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ...core.config import settings
from ...models.schemas import SpectrogramResponse
from ...services.spectrogram import generate_spectrogram

router = APIRouter(tags=["spectrogram"]) 


class SpectrogramRequest(BaseModel):
	file_id: str


@router.post("/spectrogram", response_model=SpectrogramResponse)
def create_spectrogram(req: SpectrogramRequest):
	# Locate uploaded file
	for ext in (".wav", ".mp3", ".flac", ".ogg", ".m4a"):
		candidate = settings.DATA_DIR / f"{req.file_id}{ext}"
		if candidate.exists():
			out_path = generate_spectrogram(req.file_id, candidate)
			return SpectrogramResponse(file_id=req.file_id, image_url=f"/visuals/{out_path.name}")
	raise HTTPException(status_code=404, detail="File not found for provided file_id")