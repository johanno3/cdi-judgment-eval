FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir -e .
COPY config ./config
COPY grading ./grading
COPY tasks ./tasks

# Results are written to /app/results; mount a volume there to keep them.
# Pass the API key with:  docker run -e OPENROUTER_API_KEY=... cdieval generate ...
ENTRYPOINT ["cdieval"]
CMD ["--help"]
