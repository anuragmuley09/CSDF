from __future__ import annotations

from pathlib import Path
import librosa

from ..models.schemas import MetadataResponse


def extract_metadata(file_id: str, path: Path) -> MetadataResponse:
    """Load audio file and compute basic metadata.
    Returns MetadataResponse; bit depth not easily derivable via librosa so omitted.
    """
    # mono=False to preserve channel count if possible
    y, sr = librosa.load(path, sr=None, mono=False)

    if y.ndim == 1:
        channels = 1
        num_frames = y.shape[0]
    else:
        channels = y.shape[0]
        num_frames = y.shape[1]

    duration_seconds = num_frames / sr if sr else 0.0

    return MetadataResponse(
        file_id=file_id,
        duration_seconds=float(duration_seconds),
        sample_rate=int(sr),
        channels=int(channels),
        bit_depth=None,
        num_frames=int(num_frames),
    )
