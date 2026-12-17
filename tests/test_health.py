from datetime import datetime, timedelta, timezone

import pytest

from app.views import app


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("/healthz/live", {"status": "alive"}),
        ("/healthz/ready", {"status": "ready", "database": "not_connected_yet"}),
    ],
)
def test_health_endpoint(path, expected):
    response = app.test_client().get(path)

    assert response.status_code == 200
    assert response.is_json
    body = response.get_json()
    timestamp = datetime.fromisoformat(body.pop("timestamp"))
    assert body == expected
    assert timestamp.utcoffset() == timedelta(0)
    assert abs(datetime.now(timezone.utc) - timestamp) < timedelta(seconds=5)
