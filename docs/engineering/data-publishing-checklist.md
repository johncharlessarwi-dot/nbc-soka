# Data publishing checklist — NBC Ligi Kuu Data

## Source collection
- Respect source terms, robots guidance, and reasonable request rates.
- Set explicit connection/read timeouts and bounded response sizes.
- Validate final response URL and permitted origin after redirects.
- Retry transient failures finitely with backoff.
- Never treat empty or malformed responses as a successful empty season.

## Data validation
- Validate identifiers, season references, team names, and match status.
- Parse dates and scores strictly; preserve unknown values rather than inventing defaults.
- Detect duplicate match IDs and conflicting updates.
- Check standings and match data refer to the same season.
- Preserve source metadata and collection timestamps where supported.

## Publication
- Write generated datasets atomically.
- Keep last known-good data if scraping or validation fails.
- Include schema/version metadata for consumers.
- Do not expose local filesystem paths or secrets in API responses.

## Verification
Run configured Python tests and static checks. Test malformed payloads, timeouts, oversized responses, redirects, duplicates, and partial season data. Investigate unexpected mass deletions before publishing.
