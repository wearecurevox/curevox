FROM python:3.11-slim

# system deps for audio/image/pdf libs
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    ffmpeg \
    libsndfile1 \
    libgl1 \
    libcairo2 \
    libpango-1.0-0 \
    libgdk-pixbuf-xlib-2.0-0 \
    pango1.0-tools \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# copy application
COPY . .

ENV FLASK_ENV=production

CMD ["gunicorn", "--worker-class", "gthread", "-w", "2", "-b", "0.0.0.0:5001", "app:app"]
