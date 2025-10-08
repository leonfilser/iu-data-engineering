FROM python:3.13-alpine

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY dataset /app/dataset

COPY main.py .

CMD ["python", "main.py"]