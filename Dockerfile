FROM python:3.12-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# runtime libs commonly needed by rembg/onnxruntime/opencv
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 libglib2.0-0 libgomp1 \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# ensure ort is present (CPU)
RUN python -m pip install --upgrade pip \
 && pip install --no-cache-dir onnxruntime \
 && pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["python", "app.py"]





# FROM python:3.12

# COPY u2net.onnx /home/.u2net/u2net.onnx

# WORKDIR /app

# COPY requirements.txt .

# RUN pip install --no-cache-dir -r requirements.txt

# COPY . .

# EXPOSE 5100

# CMD ["python", "app.py"]