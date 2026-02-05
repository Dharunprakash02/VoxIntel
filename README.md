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
- `render.yaml` — Render deployment configuration
- `aptfile` — System dependencies for Render

## Deployment on Render

### Quick Deploy

1. **Push to GitHub**: Ensure your code is pushed to a GitHub repository

2. **Create Web Service on Render**:
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository: `Dharunprakash02/VoxIntel`
   - Configure the following settings:

### Render Configuration

| Setting | Value |
|---------|-------|
| **Name** | `VoxIntel` (or your preferred name) |
| **Region** | `Oregon (US West)` |
| **Branch** | `main` |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn main:app --host 0.0.0.0 --port $PORT` |

### Environment Variables

Add the following environment variable in Render:

| Key | Value | Notes |
|-----|-------|-------|
| `API_KEY` | `<your-secret-key>` | Generate a secure random string |
| `PYTHON_VERSION` | `3.11.0` | Optional, specifies Python version |

> **Note**: Render will automatically set the `PORT` environment variable.

### System Dependencies

The `aptfile` in the root directory tells Render to install `ffmpeg` automatically. No additional configuration needed.

### After Deployment

1. Your API will be available at: `https://voxintel.onrender.com` (or your chosen name)
2. Test the API:
   ```bash
   curl -X POST "https://voxintel.onrender.com/detect-voice" \
     -H "x-api-key: YOUR_API_KEY" \
     -F "file=@/path/to/audio.aac"
   ```
3. Access API docs at: `https://voxintel.onrender.com/docs`

### Important Notes

- **Free Tier**: Services on the free tier spin down after 15 minutes of inactivity. First request after inactivity may take 30-60 seconds.
- **API Key Security**: Never commit your production API key to the repository. Always use Render's environment variables.
- **Logs**: View logs in the Render dashboard under your service's "Logs" tab.

---
Created to help set up and run the project locally and deploy to Render.
