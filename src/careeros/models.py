from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class DecisionStatus(StrEnum):
    REVIEW = "review"
    SHORTLISTED = "shortlisted"
    SKIPPED = "skipped"
    EXPIRED = "expired"


class EvidenceLevel(StrEnum):
    ALERT_ONLY = "alert-only"
    JD_SNAPSHOT = "jd-snapshot"
    PAGE_REVERIFIED = "page-reverified"


class LocationMatch(StrEnum):
    CONFIRMED = "confirmed"
    POSSIBLE = "possible"
    UNKNOWN = "unknown"
    NONE = "none"


class Fit(StrEnum):
    STRONG = "strong"
    MODERATE = "moderate"
    WEAK = "weak"
    UNKNOWN = "unknown"


class Recommendation(StrEnum):
    APPLY = "apply"
    REVIEW = "review"
    SKIP = "skip"


class ApplicationStatus(StrEnum):
    PREPARING = "preparing"
    READY = "ready"
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    OFFER = "offer"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"
    CLOSED = "closed"


class VerificationStatus(StrEnum):
    USER_ASSERTED = "user-asserted"
    DOCUMENTED = "documented"
    PENDING = "pending-confirmation"


class JobCandidate(StrictModel):
    source_platform: Literal["jobsdb", "linkedin", "company", "manual", "unknown"]
    source_message_id: str | None = None
    source_received_at: datetime | None = None
    lead_index: int = Field(default=0, ge=0)
    external_job_id: str | None = None
    title: str
    company: str
    location: str = "unknown"
    location_raw: str = "unknown"
    canonical_url: HttpUrl
    evidence_level: EvidenceLevel = EvidenceLevel.ALERT_ONLY
    jd_markdown: str | None = None
    captured_at: datetime | None = None
    notes: str | None = None
    employment_type: str = "unknown"
    job_category: str = "unknown"
    work_mode: str = "unknown"
    salary: str = "unknown"
    visa_sponsorship: str = "unknown"
    parse_confidence: Literal["high", "medium", "low"] = "medium"
    company_ref: str | None = None
    matched_location_watches: list[str] = Field(default_factory=list)
    location_match: LocationMatch = LocationMatch.UNKNOWN
    matched_company_watches: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_evidence(self) -> "JobCandidate":
        if self.evidence_level != EvidenceLevel.ALERT_ONLY and not self.jd_markdown:
            raise ValueError("jd_markdown is required for jd-snapshot or page-reverified")
        if self.jd_markdown and len(self.jd_markdown.strip()) < 80:
            raise ValueError("jd_markdown is too short to be a complete JD snapshot")
        return self


class AssessmentRequirement(StrictModel):
    requirement: str
    experience_refs: list[str] = Field(default_factory=list)
    judgment: Literal["match", "partial", "gap", "unknown"]
    rationale: str

    @model_validator(mode="after")
    def validate_experience_refs(self) -> "AssessmentRequirement":
        if self.judgment in {"match", "partial"} and not self.experience_refs:
            raise ValueError(
                "experience_refs is required when judgment is match or partial"
            )
        return self


class AssessmentInput(StrictModel):
    job_ref: str
    requirements: Annotated[list[AssessmentRequirement], Field(min_length=1)]
    qualification_fit: Fit
    opportunity_fit: Fit
    recommendation: Recommendation
    summary: str
    risks_and_unknowns: list[str] = Field(default_factory=list)


class ApplicationPackInput(StrictModel):
    job_ref: str
    application_id: str | None = None
    resume_markdown: str
    source_experiences: Annotated[list[str], Field(min_length=1)]
    cover_letter_mode: Literal["auto", "yes", "no"] = "auto"
    jd_requires_cover_letter: bool = False
    cover_letter_markdown: str | None = None
    expected_existing_resume_sha256: str | None = None

    @model_validator(mode="after")
    def validate_cover_letter(self) -> "ApplicationPackInput":
        should_write = self.cover_letter_mode == "yes" or (
            self.cover_letter_mode == "auto" and self.jd_requires_cover_letter
        )
        if should_write and not self.cover_letter_markdown:
            raise ValueError("cover_letter_markdown is required by cover letter policy")
        if not should_write and self.cover_letter_markdown:
            raise ValueError("cover_letter_markdown supplied while cover letter policy is off")
        return self


class FreezeApplicationInput(StrictModel):
    application_ref: str
    resume_pdf: str
    cover_letter_pdf: str | None = None
    frozen_at: datetime | None = None


class ReviewInput(StrictModel):
    source_platform: Literal["jobsdb", "linkedin", "company", "manual", "unknown"]
    reason: str
    source_reference: str | None = None
    public_url: HttpUrl | None = None
    notes: str | None = None
