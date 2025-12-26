FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --retries 10 --timeout 120 -r /app/requirements.txt

COPY src /app/src
ENV PYTHONPATH=/app/src

EXPOSE 13052
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "13052"]
