import logging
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


def test_logs_one_line_without_driver_details(client, caplog):
    # Probes repeat every few seconds during an outage: one short line each, and no
    # driver message, which can name hosts and users.
    db_error = OperationalError('password authentication failed for user "dhvani"')
    # Independent of the developer's LOG_LEVEL: DEBUG would add the traceback record,
    # ERROR would drop the warning.
    caplog.set_level(logging.WARNING, logger="core.views")

    with mock.patch.object(connection, "cursor", side_effect=db_error):
        client.get(HEALTH_URL)

    [record] = [r for r in caplog.records if r.name == "core.views"]
    assert record.levelname == "WARNING"
    assert record.exc_info is None
    assert record.getMessage() == "Health check: database unreachable (OperationalError)"


@pytest.mark.django_db
def test_does_not_require_authentication(client):
    # Load balancers and uptime monitors call this without credentials.
    assert client.get(HEALTH_URL).status_code == 200


def test_only_allows_get(client):
    assert client.post(HEALTH_URL).status_code == 405
