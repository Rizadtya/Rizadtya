FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir poetry

COPY pyproject.toml poetry.lock* ./
RUN poetry install --no-root --no-interaction --no-ansi

# NOTE: done last to avoid re-run of previous steps
COPY . .

# TODO: hypercorn
CMD ["poetry", "run", "python", "cock.py"]