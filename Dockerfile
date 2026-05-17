FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN adduser --disabled-password --gecos '' genesis && chown -R genesis:genesis /app
USER genesis

EXPOSE 5000

CMD ["python", "manage.py", "run", "--host", "0.0.0.0"]
