from pydantic import BaseModel
from typing import Optional, List

class ErrorResponse(BaseModel):
    detail: str

class UploadResponse(BaseModel):
    file_id: str
    filename: str
    content_type: str
    size_bytes: int

class MetadataResponse(BaseModel):
    file_id: str
    duration_seconds: float
    sample_rate: int
    channels: int
    bit_depth: Optional[int] = None
    num_frames: Optional[int] = None

class SpectrogramResponse(BaseModel):
    file_id: str
    image_url: str

class TamperDetectionResponse(BaseModel):
    file_id: str
    image_url: str
    suspicious_points: List[int]
    tamper_likelihood: Optional[float] = None
    details: Optional[str] = None

class ReportSummary(BaseModel):
    file_id: str
    report_url: str

class ReportResponse(BaseModel):
    file_id: str
    report_url: str
    metadata: MetadataResponse
    tamper: Optional[TamperDetectionResponse] = None
    spectrogram: Optional[SpectrogramResponse] = None

class FilesListResponse(BaseModel):
    files: List[str]
