from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # non-GUI backend
import matplotlib.pyplot as plt
import numpy as np
import librosa
import librosa.display

from ..core.config import settings


def generate_spectrogram(file_id: str, path: Path) -> Path:
    y, sr = librosa.load(path, sr=None)
    D = librosa.amplitude_to_db(np.abs(librosa.stft(y)), ref=np.max)

    plt.figure(figsize=(10, 4))
    librosa.display.specshow(D, sr=sr, x_axis="time", y_axis="log")
    plt.colorbar(format="%+2.0f dB")
    plt.title("Spectrogram")
    plt.tight_layout()

    out_name = f"{file_id}_spectrogram.png"
    out_path = settings.VISUALS_DIR / out_name
    plt.savefig(out_path)
    plt.close()

    return out_path
