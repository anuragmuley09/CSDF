from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import librosa

from ..core.config import settings


def detect_tampering(file_id: str, path: Path):
    """Basic tamper heuristic: large RMS energy discontinuities.
    Returns (image_path, suspicious_points:list[int]).
    """
    y, sr = librosa.load(path, sr=None)
    energy = librosa.feature.rms(y=y)[0]
    diffs = np.diff(energy)
    threshold = np.mean(np.abs(diffs)) * 3
    suspicious_points = np.where(np.abs(diffs) > threshold)[0]

    plt.figure(figsize=(10, 4))
    plt.plot(energy, label="RMS Energy")
    if suspicious_points.size:
        plt.scatter(suspicious_points, energy[suspicious_points], color="red", label="Suspicious")
    plt.title("Tamper Detection (Energy Levels)")
    plt.legend()
    plt.tight_layout()

    out_name = f"{file_id}_tamper.png"
    out_path = settings.VISUALS_DIR / out_name
    plt.savefig(out_path)
    plt.close()

    return out_path, suspicious_points.tolist()
