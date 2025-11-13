from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ...core.config import settings
from ...models.schemas import TamperDetectionResponse
from ...services.tamper_detection import detect_tampering

router = APIRouter(tags=["tamper"]) 


class TamperRequest(BaseModel):
	file_id: str


@router.post("/tamper", response_model=TamperDetectionResponse)
def tamper_analysis(req: TamperRequest):
	for ext in (".wav", ".mp3", ".flac", ".ogg", ".m4a"):
		candidate = settings.DATA_DIR / f"{req.file_id}{ext}"
		if candidate.exists():
			img_path, suspicious = detect_tampering(req.file_id, candidate)
			return TamperDetectionResponse(
				file_id=req.file_id,
				image_url=f"/visuals/{img_path.name}",
				suspicious_points=suspicious,
				tamper_likelihood=None,
				details="Energy discontinuity heuristic"
			)
	raise HTTPException(status_code=404, detail="File not found for provided file_id")