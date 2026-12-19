import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Channels wraps this with a protocol router when the voice WebSocket arrives (Phase 2.3).
application = get_asgi_application()
