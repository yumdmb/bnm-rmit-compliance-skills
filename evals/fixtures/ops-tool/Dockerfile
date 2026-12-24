FROM python:3.13-slim
COPY . /srv
WORKDIR /srv
RUN pip install --require-hashes -r requirements.txt
USER 10001
HEALTHCHECK CMD ["python", "-m", "app.health"]
CMD ["python", "-m", "app"]
