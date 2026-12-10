# Seraphiel Council v0.1 — same image runs locally and in any cloud.
FROM python:3.12-slim
WORKDIR /app
COPY council/ ./council/
COPY cli.py api.py COUNCIL.md ./
# No API keys in the image. Keys come from environment at runtime.
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python3", "api.py"]
