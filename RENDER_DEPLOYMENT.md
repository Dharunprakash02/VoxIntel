# Render Deployment Guide for VoxIntel

This guide provides step-by-step instructions for deploying VoxIntel to Render.

## Prerequisites

- GitHub account with your VoxIntel repository pushed
- Render account (free tier available at https://render.com)

## Deployment Steps

### 1. Prepare Your Repository

Ensure these files are in your repository:
- ✅ `main.py` - FastAPI application
- ✅ `requirements.txt` - Python dependencies
- ✅ `aptfile` - System dependencies (ffmpeg)
- ✅ `render.yaml` - Render configuration (optional, for infrastructure as code)

### 2. Create Web Service on Render

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub account if not already connected
4. Select your repository: `Dharunprakash02/VoxIntel`

### 3. Configure Service Settings

Fill in the following configuration:

#### Basic Settings
- **Name**: `VoxIntel` (or any unique name)
- **Region**: `Oregon (US West)` (or your preferred region)
- **Branch**: `main`
- **Root Directory**: Leave blank (unless your code is in a subdirectory)

#### Build & Deploy Settings
- **Runtime**: `Python 3`
- **Build Command**: 
  ```bash
  pip install -r requirements.txt
  ```
- **Start Command**: 
  ```bash
  uvicorn main:app --host 0.0.0.0 --port $PORT
  ```

#### Instance Type
- **Plan**: `Free` (or select a paid plan for better performance)

### 4. Environment Variables

Click **"Add Environment Variable"** and add:

| Key | Value | Description |
|-----|-------|-------------|
| `API_KEY` | `<generate-secure-key>` | Your secret API key for authentication |
| `PYTHON_VERSION` | `3.11.0` | Python version (optional) |

> **Security Tip**: Generate a strong random API key using:
> ```bash
> python -c "import secrets; print(secrets.token_urlsafe(32))"
> ```

### 5. Deploy

1. Click **"Create Web Service"**
2. Render will automatically:
   - Install system dependencies from `aptfile` (ffmpeg)
   - Install Python packages from `requirements.txt`
   - Start your application with the start command

### 6. Monitor Deployment

- Watch the **Logs** tab for deployment progress
- Wait for the message: `Application startup complete`
- Your service URL will be: `https://voxintel.onrender.com` (or your chosen name)

### 7. Test Your API

Once deployed, test your API:

```bash
# Test root endpoint
curl https://voxintel.onrender.com/

# Test voice detection (replace with your API key)
curl -X POST "https://voxintel.onrender.com/detect-voice" \
  -H "x-api-key: YOUR_API_KEY" \
  -F "file=@sample_audio.mp3"
```

Access interactive API docs at: `https://voxintel.onrender.com/docs`

## Configuration Reference

### Build Command
```bash
pip install -r requirements.txt
```
This installs all Python dependencies listed in `requirements.txt`.

### Start Command
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```
- `--host 0.0.0.0`: Binds to all network interfaces (required for Render)
- `--port $PORT`: Uses Render's dynamic port assignment

### System Dependencies (aptfile)
```
ffmpeg
```
Render automatically installs packages listed in `aptfile` using apt-get.

## Troubleshooting

### Deployment Fails
- Check the **Logs** tab for error messages
- Verify `requirements.txt` has correct package names
- Ensure `aptfile` contains only valid apt package names

### API Returns 401 Unauthorized
- Verify you're sending the correct `x-api-key` header
- Check that the `API_KEY` environment variable is set in Render

### Audio Processing Errors
- Ensure `aptfile` contains `ffmpeg`
- Check logs for ffmpeg-related errors
- Verify audio file format is supported

### Service is Slow to Respond
- **Free tier limitation**: Services spin down after 15 minutes of inactivity
- First request after inactivity takes 30-60 seconds to wake up
- Consider upgrading to a paid plan for always-on service

## Free Tier Limitations

- **Spin Down**: Services sleep after 15 minutes of inactivity
- **Build Time**: Limited monthly build minutes
- **Bandwidth**: 100 GB/month
- **Cold Start**: 30-60 seconds for first request after sleep

## Next Steps

- Set up custom domain (available on paid plans)
- Configure auto-deploy on git push
- Set up health checks and monitoring
- Review Render logs for performance optimization

---

**Need Help?** Check [Render Documentation](https://render.com/docs) or [Render Community](https://community.render.com/)
