FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["sh", "-c", "mkdir -p /app/instance && flask db upgrade && python seed.py && python manage.py run --host 0.0.0.0 --debug"]
