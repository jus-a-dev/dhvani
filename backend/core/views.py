import logging

from django.db import Error as DatabaseDriverError
from django.db import connection
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

logger = logging.getLogger(__name__)


class HealthView(APIView):
    """Whether the API is up and can reach its database.

    Public so load balancers and uptime monitors can call it. The response never
    includes error details: those can contain hostnames or usernames.
    """

    permission_classes = [AllowAny]
    # No session lookup: a health check must not depend on the session store.
    authentication_classes = []

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
        # django.db.Error, not DatabaseError: InterfaceError isn't a DatabaseError.
        except DatabaseDriverError as exc:
            # One line with the exception type only: probes repeat every few seconds,
            # and driver messages can name hosts and users. Details at DEBUG level.
            logger.warning("Health check: database unreachable (%s)", type(exc).__name__)
            logger.debug("Health check failure details", exc_info=True)
            return Response(
                {"status": "error", "database": "unavailable"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response({"status": "ok", "database": "ok"})
