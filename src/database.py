import os
import psycopg
from src.models import IntegrationEvent

def get_connection():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]
    )


def save_event(event: IntegrationEvent) -> int:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO integration_events (
                    service,
                    endpoint,
                    status_code,
                    response_time_ms,
                    success,
                    retry_count
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id;
                """,
                (
                    event.service,
                    event.endpoint,
                    event.status_code,
                    event.response_time_ms,
                    event.success,
                    event.retry_count
                )
            )

            return cursor.fetchone()[0]

        