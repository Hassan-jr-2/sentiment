# Base image
# FROM runpod/base:0.4.2-cuda11.8.0
FROM python:3.11-bullseye

ENV HF_HUB_ENABLE_HF_TRANSFER=0

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies (Worker Template)
COPY builder/requirements.txt /requirements.txt

RUN python3.11 -m pip install --upgrade pip && \
    python3.11 -m pip install --upgrade -r /requirements.txt --no-cache-dir && \
    rm /requirements.txt


# Add src files (Worker Template)
ADD src .

CMD python3.11 -u /rp_handler.py