# Application data contract

The authoritative schemas are:

- `schemas/assessment.schema.json`
- `schemas/application-pack.schema.json`
- `schemas/freeze-application.schema.json`

An Assessment requirement contains the JD text, direct Experience Library note paths,
`match | partial | gap | unknown`, and a short rationale. `match` and `partial` require at
least one `experience_refs` entry. `gap` and `unknown` may use an empty list.

`source_experiences` lists the Experience Library notes actually used for the resume. The
writer rejects missing records, records outside `experiences/`, unsupported note types, and
records whose whole-note `source_status` is `pending-confirmation`. This is a provenance
boundary, not a per-sentence truth checker; the Skill must enforce the writing policy.

When updating an existing tailored resume, read its SHA-256 and pass it as `expected_existing_resume_sha256`. A hash mismatch is a concurrent/manual-edit conflict and must stop the write.

The writer creates:

```text
applications/<application-id>/
├── application.md
├── resume-en.md
└── optional cover-letter-en.md
```

It never writes a PDF. Obsidian exports remain local and are frozen separately with
`careeros freeze-application`. Freezing records Markdown/PDF hashes and moves the
Application to `ready`; it does not prove that an employer received the application.

Legacy application folders may still contain `claim-audit.md`. Keep them readable for
historical verification, but do not create Claim Audit files for new application packs.
