# ==========================================
# STAGE 1: Compilation & Dependency Builder
# ==========================================
FROM python:3.11-slim AS builder

# 1. Prevent Python from writing .pyc files to disk and force unbuffered logging
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /build

# 2. Install essential system build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 3. Copy dependency matrix and build isolated package wheels
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# ==========================================
# STAGE 2: Final Production Runtime Environment
# ==========================================
FROM python:3.11-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

WORKDIR /workspace

# 4. Create a non-privileged system user for security isolation
RUN groupadd -g 10001 appgroup && \
    useradd -u 10001 -g appgroup -m -s /bin/bash appuser

# 5. Extract only the compiled dependencies from the builder layer
COPY --from=builder /root/.local /home/appuser/.local
COPY --from=builder /build /workspace

# 6. Bring application source logic into deployment environment
COPY app/ /workspace/app/

# 7. Configure correct permission ownership parameters across execution spaces
RUN chown -R appuser:appgroup /workspace

# 8. Switch execution environment state context to the secure user
USER appuser
ENV PATH=/home/appuser/.local/bin:$PATH

# 9. Expose network port boundary hook
EXPOSE 8000

# 10. Configure operational health checks handled natively by runtime environments
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD curl --fail http://localhost:8000/health || exit 1

# 11. Boot the ASGI web server engine running production thresholds
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
