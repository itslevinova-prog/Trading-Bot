FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY bot.py .
COPY tradingbot/ tradingbot/
COPY tests/ tests/
RUN python -m pytest tests -q && python bot.py --help
RUN mkdir -p /state && chown 10001:10001 /state
USER 10001:10001
WORKDIR /state
ENTRYPOINT ["python", "/app/bot.py", "paper"]
