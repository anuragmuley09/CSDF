from __future__ import annotations

import os
import uuid
from pathlib import Path
from typing import Tuple

from fastapi import UploadFile, HTTPException

from ..core.config import settings

ALLOWED_EXTENSIONS = {".wav", ".mp3", ".flac", ".ogg", ".m4a"}
ALLOWED_CONTENT_TYPES = {
    "audio/wav",
    "audio/x-wav",
    "audio/mpeg",
    "audio/flac",
    "audio/ogg",
    "audio/mp4",
    "audio/aac",
}


def _validate_upload(file: UploadFile) -> str:
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=415, detail=f"Unsupported file extension: {ext}")
    if file.content_type and file.content_type not in ALLOWED_CONTENT_TYPES:
        # Be lenient: only warn strictly if provided and mismatched
        pass
    return ext


def save_upload(file: UploadFile) -> Tuple[str, Path, int]:
    """Save uploaded file to DATA_DIR with a UUID filename.

    Returns (file_id, saved_path, size_bytes)
    """
    ext = _validate_upload(file)
    file_id = str(uuid.uuid4())
    dest_path = settings.DATA_DIR / f"{file_id}{ext}"

    size = 0
    with dest_path.open("wb") as out:
        while True:
            chunk = file.file.read(1024 * 1024)
            if not chunk:
                break
            size += len(chunk)
            out.write(chunk)

    return file_id, dest_path, size
