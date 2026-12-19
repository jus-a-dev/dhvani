import base64
import secrets

import pytest
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory
from rest_framework.views import APIView

from accounts.models import User


class _ViewWithoutPermissionSettings(APIView):
    def get(self, request):
        return Response({"secret": "business data"})


def test_views_reject_anonymous_requests_unless_they_opt_out():
    request = APIRequestFactory().get("/anything/")

    response = _ViewWithoutPermissionSettings.as_view()(request)

    assert response.status_code == 403


@pytest.mark.django_db
def test_http_basic_credentials_are_not_accepted():
    # Valid credentials, so only the missing BasicAuthentication class can reject them.
    password = secrets.token_urlsafe()
    User.objects.create_user("owner", password=password)
    credentials = base64.b64encode(f"owner:{password}".encode()).decode()
    request = APIRequestFactory().get("/anything/", HTTP_AUTHORIZATION=f"Basic {credentials}")

    response = _ViewWithoutPermissionSettings.as_view()(request)

    assert response.status_code == 403


def test_api_does_not_serve_html(client):
    # A browser asking only for HTML gets nothing: the browsable API is off.
    response = client.get("/api/v1/health/", HTTP_ACCEPT="text/html")

    assert response.status_code == 406
    assert response["Content-Type"] == "application/json"


def test_project_uses_the_custom_user_model():
    assert get_user_model() is User
