FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5006

CMD ["gunicorn", "playwright_midway_dashboard:app", "--bind", "0.0.0.0:5006"]