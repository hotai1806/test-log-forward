FROM python:3.13-slim

WORKDIR /app

COPY main.py .

# No dependencies needed
CMD ["python", "main.py"]
