# ====================
# 1. Stage: Build deps
# ====================
FROM python:3.12-slim AS builder

WORKDIR /app
COPY requirements.txt .

RUN pip install --upgrade pip \
    && pip install --no-cache-dir --prefix=/install -r requirements.txt

# ====================
# 2. Stage: Runtime
# ====================
FROM python:3.12-slim
WORKDIR /app

COPY --from=builder /install /usr/local

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]