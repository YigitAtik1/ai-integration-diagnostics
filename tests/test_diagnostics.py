from src.models import IntegrationEvent
from src.diagnostics import diagnose_event
import pytest


@pytest.mark.parametrize(
    "status_code, expected_rule, expected_category",
    [
        (401, "HTTP-001", "authentication_failure"),
        (403, "HTTP-002", "authorization_failure"),
        (500, "HTTP-003", "server_side_failure"),
        (502, "HTTP-003", "server_side_failure"),
        (503, "HTTP-003", "server_side_failure"),
        (599, "HTTP-003", "server_side_failure"),
    ]
)
def test_diagnose_event_with_matching_rule(
    status_code, expected_rule, expected_category
):
    event = IntegrationEvent(
        service="payment-api",
        endpoint="/payments",
        status_code=status_code,
        response_time_ms=125.5,
        success=False,
        retry_count=1
    )

    result = diagnose_event(event)

    assert result is not None
    assert result.rule_id == expected_rule
    assert result.category == expected_category
    assert result.severity == "error"
    assert f"Status code: {status_code}" in result.evidence


@pytest.mark.parametrize(
    "status_code",
    [200, 400, 402, 404, 499]
)
def test_diagnose_event_without_matching_rule(status_code):
    event = IntegrationEvent(
        service="payment-api",
        endpoint="/payments",
        status_code=status_code,
        response_time_ms=125.5,
        success=(status_code == 200),
        retry_count=0
    )

    result = diagnose_event(event)

    assert result is None