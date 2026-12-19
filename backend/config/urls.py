from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Internal tool for maintainers, not part of the product UI (ADR 0001).
    path("admin/", admin.site.urls),
    path("api/v1/", include("core.urls")),
]
