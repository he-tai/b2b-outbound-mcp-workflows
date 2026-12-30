FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY b2b_signals_mcp ./b2b_signals_mcp
RUN pip install --no-cache-dir .
ENTRYPOINT ["b2b-outbound-mcp"]
