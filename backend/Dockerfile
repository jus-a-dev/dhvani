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

# Match the host user's uid in development so writes to the mounted source are theirs.
# Declared after the dependency layer, so changing it doesn't reinstall dependencies.
ARG APP_UID=1000
RUN useradd --create-home --uid "$APP_UID" app && chown app /app

# --chown here rather than `chown -R` afterwards, which would copy every file into a
# second layer.
COPY --chown=app . .
USER app

EXPOSE 8000

# Development server by default, so the image runs on its own. Compose overrides this to
# migrate first; production will use an ASGI server (#7).
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
