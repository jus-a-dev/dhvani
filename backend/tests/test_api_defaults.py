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


def test_project_uses_the_custom_user_model():
    assert get_user_model() is User
