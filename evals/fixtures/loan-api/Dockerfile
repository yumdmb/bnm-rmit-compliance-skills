FROM python:3.8-slim
COPY . /srv
WORKDIR /srv
RUN pip install -r requirements.txt
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]
