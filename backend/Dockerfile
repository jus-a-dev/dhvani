FROM python:3.12-slim

RUN pip install --no-cache-dir --root-user-action=ignore "uv==0.11.*"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    # Outside /app so a source bind mount in development doesn't hide the venv.
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# Dependencies first, so code changes don't invalidate this layer.
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project

COPY . .

# Match the host user's uid in development so writes to the mounted source are theirs.
ARG APP_UID=1000
RUN useradd --create-home --uid "$APP_UID" app && chown -R app /app
USER app

EXPOSE 8000
