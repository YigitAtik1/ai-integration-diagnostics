from src.models import IntegrationEvent, DiagnosticResult


def diagnose_event(event: IntegrationEvent) -> DiagnosticResult | None:
    if event.status_code == 401:
        return DiagnosticResult(
            rule_id="HTTP-001",
            category="authentication_failure",
            severity="error",
            probable_cause="Invalid or missing authentication credentials",
            evidence=[f"Status code: {event.status_code}"],
            recommended_action="Verify authentication credentials and try again"
        )
    elif event.status_code == 403:
        return DiagnosticResult(
            rule_id="HTTP-002",
            category="authorization_failure",
            severity="error",
            probable_cause="Insufficient permissions or access policy restrictions",
            evidence=[f"Status code: {event.status_code}"],
            recommended_action="Check user permissions and access control settings"
        )
    elif 500 <= event.status_code <= 599:
        return DiagnosticResult(
            rule_id="HTTP-003",
            category="server_side_failure",
            severity="error",
            probable_cause="Server-side processing or upstream service failure",
            evidence=[f"Status code: {event.status_code}"],
            recommended_action="Investigate server logs and upstream service health"
        )
    return None
