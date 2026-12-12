FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    PORT=8000

WORKDIR /app

COPY ai.py image.py server.py speechtotext.py ./
COPY static/ ./static/
COPY uploads/.gitkeep ./uploads/.gitkeep

EXPOSE 8000

CMD ["python", "server.py"]
