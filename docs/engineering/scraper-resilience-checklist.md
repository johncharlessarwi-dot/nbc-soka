# Scraper resilience checklist

The scraper must remain predictable when upstream sports sources are slow, malformed, or temporarily unavailable.

## Network boundaries
- Set explicit connect and read timeouts.
- Retry only transient failures; do not retry validation errors or other permanent client failures.
- Bound retry count and apply backoff with jitter.
- Validate configured base URLs and reject unexpected schemes or origins.
- Never forward credentials to a different origin after redirects.

## Payload validation
- Validate response status and content type before decoding.
- Reject malformed JSON and unexpected top-level shapes.
- Validate identifiers and pagination values before constructing requests.
- Keep source timestamps and provenance with normalized records.

## Storage and publication
- Write snapshots atomically and preserve the last known-good file on failure.
- Avoid publishing partial or stale data as fresh.
- Record fetch time, source, and failure reason without leaking secrets.
- Test malformed payloads, timeouts, retry exhaustion, and cross-origin redirects.
