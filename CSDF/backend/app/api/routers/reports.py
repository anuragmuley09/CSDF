from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

from ...core.config import settings
from ...models.schemas import ReportResponse, ReportSummary, MetadataResponse
from ...services.metadata_extractor import extract_metadata
from ...services.spectrogram import generate_spectrogram
from ...services.tamper_detection import detect_tampering
from ...services.report_generator import generate_report

router = APIRouter(tags=["reports"]) 


class ReportRequest(BaseModel):
	file_id: str


@router.post("/report", response_model=ReportResponse)
def build_report(req: ReportRequest):
	# Locate uploaded file
	source = None
	for ext in (".wav", ".mp3", ".flac", ".ogg", ".m4a"):
		candidate = settings.DATA_DIR / f"{req.file_id}{ext}"
		if candidate.exists():
			source = candidate
			break
	if source is None:
		raise HTTPException(status_code=404, detail="File not found for provided file_id")

	# Run analyses (synchronous for now)
	meta_model: MetadataResponse = extract_metadata(req.file_id, source)
	metadata_dict = meta_model.dict()
	spec_path = generate_spectrogram(req.file_id, source)
	tamper_path, suspicious = detect_tampering(req.file_id, source)
	report_path = generate_report(req.file_id, source, metadata_dict, spec_path, (tamper_path, suspicious))

	return ReportResponse(
		file_id=req.file_id,
		report_url=f"/reports/{report_path.name}",
		metadata=meta_model,  # return structured metadata
		tamper=None,
		spectrogram=None,
	)


@router.get("/reports", response_model=List[ReportSummary])
def list_reports():
	out: List[ReportSummary] = []
	for p in settings.REPORTS_DIR.glob("*_report.pdf"):
		file_id = p.name.split("_report.txt")[0]
		out.append(ReportSummary(file_id=file_id, report_url=f"/reports/{p.name}"))
	return out