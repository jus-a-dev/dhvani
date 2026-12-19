from unittest import mock

import pytest
from django.db import InterfaceError, OperationalError, connection

HEALTH_URL = "/api/v1/health/"


@pytest.mark.django_db
def test_reports_ok_when_database_is_reachable(client):
    response = client.get(HEALTH_URL)

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


# InterfaceError (e.g. "connection already closed") is not a DatabaseError subclass.
@pytest.mark.parametrize("error_class", [OperationalError, InterfaceError])
def test_reports_unavailable_without_leaking_the_error(client, error_class):
    db_error = error_class('password authentication failed for user "dhvani"')

    with mock.patch.object(connection, "cursor", side_effect=db_error):
        response = client.get(HEALTH_URL)

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unavailable"}
    assert b"password" not in response.content


@pytest.mark.django_db
def test_does_not_require_authentication(client):
    # Load balancers and uptime monitors call this without credentials.
    assert client.get(HEALTH_URL).status_code == 200


def test_only_allows_get(client):
    assert client.post(HEALTH_URL).status_code == 405
