FROM python:3.13-slim
RUN groupadd -r -g 10001 app \
&& useradd --no-log-init -r -u 10001 -g app app
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/* .
USER app
EXPOSE 8080
STOPSIGNAL SIGINT
HEALTHCHECK --interval=30s --timeout=3s \
CMD python -c "import urllib.request as r; \
r.urlopen('http://localhost:8080/', timeout=2)"
CMD ["python", "server_mock_http.py"]

LABEL org.opencontainers.image.source="https://github.com/RAV2137/Dev_Ops_project/"
