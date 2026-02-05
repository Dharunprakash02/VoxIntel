from fastapi import FastAPI, File, UploadFile, Header, HTTPException
import librosa
import numpy as np
import os
import shutil
import subprocess
import tempfile
import traceback

# -----------------------------
# App Initialization
# -----------------------------
app = FastAPI(
    title="AI Voice Detection API",
    description="Detect whether an audio sample is AI-generated or human-generated",
    version="1.0.0"
)

# -----------------------------
# API Key (change this)
# -----------------------------
API_KEY = os.getenv("API_KEY", "YOUR_SECRET_API_KEY")

# -----------------------------
# Root Endpoint (prevents 404)
# -----------------------------
@app.get("/")
def root():
    return {
        "message": "AI Voice Detection API is running",
        "docs_url": "/docs"
    }

# -----------------------------
# Voice Detection Logic
# -----------------------------
def detect_voice_simple(file_path: str):
    # Try to load audio; if librosa/audioread can't handle the format,
    # attempt to convert to WAV using ffmpeg and load the converted file.
    def _load_with_fallback(path: str):
        try:
            return librosa.load(path, sr=16000)
        except Exception as load_exc:
            # If librosa/audioread can't load the file, ensure ffmpeg is available
            ffmpeg_path = shutil.which("ffmpeg")
            if not ffmpeg_path:
                raise RuntimeError(
                    "Audio backend unavailable. Please install ffmpeg and ensure it's in your PATH. "
                    "On Windows you can install via scoop (scoop install ffmpeg) or add a downloaded ffmpeg/bin to PATH."
                ) from load_exc

            # Try ffmpeg conversion to a temporary WAV file
            tmp_wav = None
            try:
                tmp_fd, tmp_wav = tempfile.mkstemp(suffix=".wav")
                os.close(tmp_fd)
                cmd = [
                    ffmpeg_path,
                    "-y",
                    "-i",
                    path,
                    "-ar",
                    "16000",
                    "-ac",
                    "1",
                    tmp_wav,
                ]
                try:
                    proc = subprocess.run(cmd, capture_output=True, text=True)
                except FileNotFoundError as e:
                    raise RuntimeError("ffmpeg executable not found; install ffmpeg and ensure it's in PATH.") from e

                if proc.returncode != 0:
                    raise RuntimeError(
                        f"ffmpeg conversion failed: {proc.stderr}"
                    )
                return librosa.load(tmp_wav, sr=16000)
            finally:
                if tmp_wav and os.path.exists(tmp_wav):
                    try:
                        os.remove(tmp_wav)
                    except Exception:
                        pass

    y, sr = _load_with_fallback(file_path)

    spectral_centroid = np.mean(
        librosa.feature.spectral_centroid(y=y, sr=sr)[0]
    )
    spectral_flatness = np.mean(
        librosa.feature.spectral_flatness(y=y)[0]
    )
    zero_crossing_rate = np.mean(
        librosa.feature.zero_crossing_rate(y)[0]
    )

    confidence_ai = 0.0
    if spectral_flatness > 0.4:
        confidence_ai += 0.4
    if zero_crossing_rate < 0.08:
        confidence_ai += 0.3
    if spectral_centroid < 1500:
        confidence_ai += 0.3

    classification = (
        "AI-generated" if confidence_ai > 0.5 else "Human-generated"
    )

    return {
        "classification": classification,
        "confidence": round(float(confidence_ai), 2),
        "features": {
            "spectral_centroid": round(float(spectral_centroid), 2),
            "spectral_flatness": round(float(spectral_flatness), 4),
            "zero_crossing_rate": round(float(zero_crossing_rate), 4),
        },
        "explanation": "Rule-based spectral feature analysis"
    }

# -----------------------------
# API Endpoint
# -----------------------------
@app.post("/detect-voice")
async def detect_voice(
    file: UploadFile = File(...),
    x_api_key: str = Header(None)
):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    # Create temp directory
    os.makedirs("temp", exist_ok=True)
    file_path = f"temp/{file.filename}"

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        try:
            result = detect_voice_simple(file_path)
            return result
        except RuntimeError as e:
            # Likely ffmpeg missing or conversion failed
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            # Unexpected error: include traceback for easier debugging
            tb = traceback.format_exc()
            raise HTTPException(status_code=500, detail=f"Audio processing error: {e}\n{tb}")
    finally:
        # Clean up temp file
        if os.path.exists(file_path):
            os.remove(file_path)

# -----------------------------
# Optional: Favicon fix
# -----------------------------
@app.get("/favicon.ico")
async def favicon():
    return {}
