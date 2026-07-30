# Job ingestion data contract

Write model output to a runtime JSON file and validate it before calling the CLI. The authoritative JSON Schema is `schemas/job-candidate.schema.json`.

Minimal alert-only input:

```json
{
  "source_platform": "linkedin",
  "source_message_id": "gmail-message-reference",
  "source_received_at": "2026-07-28T11:01:57+08:00",
  "lead_index": 0,
  "external_job_id": "4443805938",
  "title": "Assistant Product Manager",
  "company": "Example Limited",
  "location": "New Territories",
  "location_raw": "香港特別行政區 新界",
  "canonical_url": "https://www.linkedin.com/jobs/view/4443805938/",
  "evidence_level": "alert-only",
  "parse_confidence": "high"
}
```

For `jd-snapshot` or `page-reverified`, also provide the full page-derived `jd_markdown` and `captured_at`. Never build `jd_markdown` from an alert summary.

Use `matched_location_watches` and `matched_company_watches` only for configured watch IDs. `location_match: confirmed` requires explicit JD location text.

If the page cannot be safely read, use `schemas/review.schema.json` and `careeros write-review`. A Review record is a successful, auditable outcome.
