# ΔCp Image Difference Web App

This web application computes normalized signed Cp differences between two CFD visualization images. It is designed to be deployable to a cloud platform for easy sharing across your organization.

## Features
- Signed difference: Image A − Image B
- Normalization with tight scale control
- Diverging colormap (RdBu_r)
- Dynamic legend based on scale
- PNG download compatible with PowerPoint
- Output preserves original image resolution

## Local Development
```bash
pip install -r requirements.txt
streamlit run delta_cp_app.py
```

## Deployment

### Option 1: Streamlit Cloud (Recommended for quick sharing)
1. Create a GitHub repository and upload this project.
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your GitHub repo.
3. Deploy the app. The main file is `delta_cp_app.py`.
4. Share the generated URL with your org.

### Option 2: Heroku (if still available)
1. Install Heroku CLI.
2. Create a `Procfile` with: `web: streamlit run delta_cp_app.py --server.port $PORT --server.headless true`
3. Deploy using Heroku Git or Docker.

### Option 3: Docker
1. Create a Dockerfile:
   ```
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["streamlit", "run", "delta_cp_app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
   ```
2. Build and run: `docker build -t delta-cp-app . && docker run -p 8501:8501 delta-cp-app`
3. Deploy to any container service (AWS ECS, Google Cloud Run, etc.).

### Option 4: Local Server
For internal org deployment, run on a local server and expose via reverse proxy.

## Usage
1. Upload baseline image (A)
2. Upload modified configuration image (B)
3. Adjust ΔCp scale in sidebar
4. View the difference image and legend
5. Download the PNG result

## Requirements
- Python 3.8+
- Streamlit
- NumPy
- Pillow
- Matplotlib
