# VoxIntel — AI Voice Detection API

Simple FastAPI service that attempts to detect whether an audio sample is AI-generated or human-generated using rule-based spectral features.

## Quickstart

1. Create and activate a Python virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # PowerShell
# or .\.venv\Scripts\activate   # cmd
```

2. Install Python dependencies:

```powershell
pip install -r requirements.txt
```

3. Install `ffmpeg` (required for some audio formats)

- Using Scoop (recommended if you have scoop):

```powershell
scoop install ffmpeg
```

- Using Chocolatey:

```powershell
choco install ffmpeg
```

- Using winget:

```powershell
winget install GyanFfmpeg.FFmpeg
```

- Manual:
  1. Download a Windows build (e.g. https://www.gyan.dev/ffmpeg/builds/).
  2. Unzip and add the `bin` folder to your system `PATH`.

Verify `ffmpeg` is available:

```powershell
ffmpeg -version
where.exe ffmpeg
```

4. Run the server:

```powershell
uvicorn main:app --reload
```

## API

- Endpoint: `POST /detect-voice`
- Header: `x-api-key` — set to the value in `main.py` (`API_KEY`)
- Form field: `file` — attach audio file

Example with `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/detect-voice" \
  -H "x-api-key: YOUR_SECRET_API_KEY" \
  -F "file=@/path/to/audio.aac"
```

## Notes & Troubleshooting

- If you receive an error containing `Audio backend unavailable. Please install ffmpeg`, install `ffmpeg` and restart the server.
- Warnings about `PySoundFile` / `audioread` are normal fallbacks — the app will try to convert unsupported audio formats to WAV using `ffmpeg`.
- If conversion fails, the server will return a 400 with FFmpeg stderr output.

## Security

- Change the `API_KEY` value in `main.py` before exposing the service.

## Useful files

- `main.py` — API server
- `.gitignore` — ignores virtualenvs, temp, IDE files

---
Created to help set up and run the project locally.
