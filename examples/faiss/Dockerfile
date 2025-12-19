FROM python:3.7-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV TF_CPP_MIN_LOG_LEVEL=2

WORKDIR /app

RUN set -eux \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
        libopenblas0 \
        libomp-dev \
    && rm -rf /var/lib/apt/lists/*
ENV LD_LIBRARY_PATH=/usr/lib/llvm-14/lib

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

RUN ldconfig

COPY . /app

CMD ["python", "main.py"]

