from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pathlib import Path

from ...core.config import settings
from ...models.schemas import MetadataResponse
from ...services.metadata_extractor import extract_metadata

router = APIRouter(tags=["metadata"]) 


class MetadataRequest(BaseModel):
	file_id: str


@router.post("/metadata", response_model=MetadataResponse)
def get_metadata(req: MetadataRequest):
	# Resolve saved file path by file_id (try common extensions)
	for ext in (".wav", ".mp3", ".flac", ".ogg", ".m4a"):
		candidate = settings.DATA_DIR / f"{req.file_id}{ext}"
		if candidate.exists():
			return extract_metadata(req.file_id, candidate)
	raise HTTPException(status_code=404, detail="File not found for provided file_id")