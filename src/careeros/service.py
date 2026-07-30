from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from .markdown import (
    atomic_write,
    read_note,
    sha256_file,
    sha256_text,
    wikilink_path,
    write_note,
)
from .models import (
    ApplicationPackInput,
    AssessmentInput,
    EvidenceLevel,
    FreezeApplicationInput,
    JobCandidate,
    ReviewInput,
)


TRACKING_PARAMS = {
    "trk",
    "tracking",
    "trackingid",
    "ref",
    "refid",
    "source",
    "src",
    "savedsearchid",
    "emailjobid",
    "utm_campaign",
    "utm_content",
    "utm_medium",
    "utm_source",
    "utm_term",
}


class CareerOSError(RuntimeError):
    pass


def canonicalize_url(value: str) -> str:
    parts = urlsplit(value.strip())
    if parts.scheme.lower() not in {"http", "https"} or not parts.netloc:
        raise CareerOSError("only public http/https URLs are accepted")
    host = parts.hostname.lower() if parts.hostname else ""
    port = f":{parts.port}" if parts.port and parts.port not in {80, 443} else ""
    path = re.sub(r"/+", "/", parts.path or "/")
    if path != "/":
        path = path.rstrip("/")
    clean_query = [
        (key, val)
        for key, val in parse_qsl(parts.query, keep_blank_values=True)
        if key.lower() not in TRACKING_PARAMS
        and not key.lower().startswith("utm_")
    ]
    return urlunsplit((parts.scheme.lower(), host + port, path, urlencode(clean_query), ""))


def slugify(value: str, *, limit: int = 70) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_value).strip("-")
    return (slug or "item")[:limit].rstrip("-")


def now_hkt() -> datetime:
    return datetime.now().astimezone()


def iso(dt: datetime | None) -> str | None:
    return dt.isoformat(timespec="seconds") if dt else None


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _ref(path: Path, root: Path) -> str:
    return f"[[{path.relative_to(root).with_suffix('').as_posix()}]]"


def _as_list(value: Any) -> list[str]:
    if not value:
        return []
    return [str(item) for item in value] if isinstance(value, list) else [str(value)]


@dataclass
class WriteResult:
    action: str
    path: Path
    job_id: str | None = None

    def json(self, root: Path) -> str:
        payload = {
            "action": self.action,
            "path": self.path.relative_to(root).as_posix(),
        }
        if self.job_id:
            payload["job_id"] = self.job_id
        return json.dumps(payload, ensure_ascii=False)


class Vault:
    def __init__(self, root: Path):
        self.root = root.resolve()

    def initialize(self) -> list[str]:
        """Create the private vault skeleton without overwriting user files."""
        directories = (
            "applications",
            "assessments",
            "companies",
            "experiences/background",
            "experiences/employment",
            "experiences/projects",
            "jobs/briefs",
            "jobs/records",
            "jobs/review",
            "jobs/snapshots",
            "profile",
            "resumes/master",
            "runtime",
            "watches/locations",
        )
        for directory in directories:
            (self.root / directory).mkdir(parents=True, exist_ok=True)

        starter_files = {
            "profile/preferences.md": (
                "---\n"
                "type: career-preferences\n"
                "status: draft\n"
                "tags:\n"
                "  - career-os/preferences\n"
                "---\n\n"
                "# 求职偏好\n\n"
                "只填写你已经确认的偏好；未知项保持 `unknown`。\n\n"
                "## 目标\n\n"
                "- Target roles: unknown\n"
                "- Preferred locations: unknown\n"
                "- Work mode: unknown\n\n"
                "## 约束\n\n"
                "- Work authorization: unknown\n"
                "- Visa sponsorship: unknown\n"
                "- Notice period: unknown\n"
                "- Salary expectation: unknown\n"
            ),
            "experiences/projects/README.md": (
                "# 如何维护项目经历\n\n"
                "用 `templates/Project Experience.md` 为一个完整项目、专项或持续性工作"
                "主题建立笔记。记录背景、本人角色、行动、成果、英文规范名称以及来源；"
                "未确认事实放在“来源与待确认”中。\n"
            ),
            "resumes/master/README.md": (
                "# Master Resume\n\n"
                "把未经职位定制的主简历放在此目录。CareerOS 只读取它作为补充事实源，"
                "不会原地修改。\n"
            ),
        }
        created: list[str] = []
        for relative_path, content in starter_files.items():
            path = self.root / relative_path
            if path.exists():
                continue
            atomic_write(path, content)
            created.append(relative_path)
        return created

    def _notes(self, folder: str) -> Iterable[tuple[Path, dict[str, Any], str]]:
        base = self.root / folder
        if not base.exists():
            return
        for path in sorted(base.rglob("*.md")):
            metadata, body = read_note(path)
            yield path, metadata, body

    def evidence_revision(self) -> str:
        """Return the revision for legacy Evidence/Claim Audit artifacts."""
        rows: list[str] = []
        for path, metadata, body in self._notes("profile/evidence"):
            if metadata.get("type") != "career-evidence":
                continue
            rows.append(
                "\0".join(
                    [
                        str(metadata.get("evidence_id", "")),
                        str(metadata.get("verification_status", "")),
                        sha256_text(body),
                    ]
                )
            )
        return sha256_text("\n".join(sorted(rows)))

    def experience_revision(self) -> str:
        rows: list[str] = []
        allowed_types = {
            "project-experience",
            "employment-record",
            "background-profile",
        }
        for path, metadata, body in self._notes("experiences"):
            if metadata.get("type") not in allowed_types:
                continue
            rows.append(
                "\0".join(
                    [
                        path.relative_to(self.root).with_suffix("").as_posix(),
                        str(metadata.get("source_status", "")),
                        sha256_text(body),
                    ]
                )
            )
        return sha256_text("\n".join(sorted(rows)))

    def _artifact_is_current(
        self, metadata: dict[str, Any], job: dict[str, Any]
    ) -> bool:
        if metadata.get("jd_hash") != job.get("jd_hash") or metadata.get("stale") is True:
            return False
        if metadata.get("experience_revision") is not None:
            return metadata.get("experience_revision") == self.experience_revision()
        if metadata.get("evidence_revision") is not None:
            return metadata.get("evidence_revision") == self.evidence_revision()
        return False

    def find_job(self, ref: str) -> tuple[Path, dict[str, Any], str]:
        raw = wikilink_path(ref) or ref
        direct = self.root / f"{raw}.md"
        if direct.exists():
            metadata, body = read_note(direct)
            if metadata.get("type") != "job-posting":
                raise CareerOSError(f"not a Job Posting: {ref}")
            return direct, metadata, body
        for path, metadata, body in self._notes("jobs/records"):
            if metadata.get("job_id") == ref or path.stem == Path(raw).name:
                return path, metadata, body
        raise CareerOSError(f"Job Posting not found: {ref}")

    def find_application(self, ref: str) -> tuple[Path, dict[str, Any], str]:
        raw = wikilink_path(ref) or ref
        direct = self.root / raw
        if direct.suffix != ".md":
            direct = direct.with_suffix(".md")
        if direct.exists():
            metadata, body = read_note(direct)
            if metadata.get("type") != "application":
                raise CareerOSError(f"not an Application: {ref}")
            return direct, metadata, body
        for path, metadata, body in self._notes("applications"):
            if metadata.get("type") != "application":
                continue
            if metadata.get("application_id") == ref or path.parent.name == Path(raw).name:
                return path, metadata, body
        raise CareerOSError(f"Application not found: {ref}")

    def find_current_application(
        self, job_ref: str, cover_letter_mode: str = "auto"
    ) -> Path | None:
        job_path, job, _ = self.find_job(job_ref)
        if job.get("evidence_level") == EvidenceLevel.ALERT_ONLY.value or not job.get(
            "jd_hash"
        ):
            return None

        expected_job = job_path.relative_to(self.root).with_suffix("").as_posix()
        for app_path, application, _ in self._notes("applications"):
            if application.get("type") != "application":
                continue
            if wikilink_path(application.get("job")) != expected_job:
                continue
            if application.get("status") not in {"preparing", "ready"}:
                continue

            assessment_ref = wikilink_path(job.get("assessment_ref"))
            resume_ref = wikilink_path(application.get("resume"))
            if not assessment_ref or not resume_ref:
                continue
            assessment_path = self.root / f"{assessment_ref}.md"
            resume_path = self.root / f"{resume_ref}.md"
            if not all(path.exists() for path in (assessment_path, resume_path)):
                continue

            assessment, _ = read_note(assessment_path)
            resume, _ = read_note(resume_path)
            if not all(
                self._artifact_is_current(metadata, job)
                for metadata in (assessment, resume)
            ):
                continue
            resume_hash = sha256_file(resume_path)
            audit_ref = wikilink_path(application.get("claim_audit"))
            if audit_ref:
                audit_path = self.root / f"{audit_ref}.md"
                if not audit_path.exists():
                    continue
                audit, _ = read_note(audit_path)
                if (
                    audit.get("status") != "pass"
                    or audit.get("resume_sha256") != resume_hash
                ):
                    continue
            else:
                try:
                    self._experience_records(
                        _as_list(application.get("source_experiences"))
                    )
                except CareerOSError:
                    continue
            if cover_letter_mode == "yes" and not application.get("cover_letter"):
                continue
            if (
                cover_letter_mode == "auto"
                and application.get("jd_requires_cover_letter") is True
                and not application.get("cover_letter")
            ):
                continue
            if (
                application.get("status") == "ready"
                and application.get("frozen_resume_markdown_sha256") != resume_hash
            ):
                continue
            return app_path
        return None

    def _job_identity(self, candidate: JobCandidate, canonical_url: str) -> tuple[str, str]:
        external_job_id = candidate.external_job_id or external_id_from_url(
            candidate.source_platform, canonical_url
        )
        if external_job_id:
            job_id = f"{candidate.source_platform}-{slugify(external_job_id, limit=80)}"
        else:
            job_id = f"{candidate.source_platform}-{sha256_text(canonical_url)[:12]}"
        filename = f"{job_id}-{slugify(candidate.title)}.md"
        return job_id, filename

    def _find_exact_job(
        self, candidate: JobCandidate, canonical_url: str
    ) -> tuple[Path, dict[str, Any], str] | None:
        for path, metadata, body in self._notes("jobs/records"):
            if (
                candidate.external_job_id
                and metadata.get("source_platform") == candidate.source_platform
                and str(metadata.get("external_job_id") or "") == candidate.external_job_id
            ):
                return path, metadata, body
            if metadata.get("canonical_url") == canonical_url:
                return path, metadata, body
            sources = metadata.get("source_refs") or []
            source_key = f"{candidate.source_message_id}:{candidate.lead_index}"
            if candidate.source_message_id and source_key in sources:
                return path, metadata, body
        return None

    def _possible_duplicate(self, candidate: JobCandidate) -> str | None:
        fingerprint = (
            slugify(candidate.company),
            slugify(candidate.title),
            slugify(candidate.location),
        )
        for _, metadata, _ in self._notes("jobs/records"):
            other = (
                slugify(str(metadata.get("company", ""))),
                slugify(str(metadata.get("title", ""))),
                slugify(str(metadata.get("location", ""))),
            )
            if fingerprint == other:
                return str(metadata.get("job_id"))
        return None

    def write_job(self, candidate: JobCandidate) -> WriteResult:
        canonical_url = canonicalize_url(str(candidate.canonical_url))
        external_job_id = candidate.external_job_id or external_id_from_url(
            candidate.source_platform, canonical_url
        )
        company_ref, company_watches = self.match_company(candidate.company)
        location_watches, location_match = self.match_location(
            candidate.location, candidate.location_raw, candidate.jd_markdown
        )
        exact = self._find_exact_job(candidate, canonical_url)
        timestamp = candidate.captured_at or candidate.source_received_at or now_hkt()
        jd_hash = sha256_text(candidate.jd_markdown.strip()) if candidate.jd_markdown else None

        if exact:
            path, metadata, body = exact
            source_key = (
                f"{candidate.source_message_id}:{candidate.lead_index}"
                if candidate.source_message_id
                else None
            )
            source_refs = _as_list(metadata.get("source_refs"))
            if source_key and source_key not in source_refs:
                source_refs.append(source_key)
            metadata["source_refs"] = source_refs
            metadata["canonical_url"] = canonical_url
            metadata["last_seen_at"] = iso(timestamp)
            metadata["company_ref"] = company_ref
            metadata["matched_company_watches"] = company_watches
            metadata["matched_location_watches"] = location_watches
            metadata["location_match"] = location_match
            action = "unchanged"
            if candidate.jd_markdown and metadata.get("jd_hash") != jd_hash:
                old_hash = metadata.get("jd_hash")
                snapshot = self._write_snapshot(
                    str(metadata["job_id"]), candidate.jd_markdown, timestamp, canonical_url
                )
                metadata["jd_snapshot"] = _ref(snapshot, self.root)
                metadata["jd_hash"] = jd_hash
                metadata["jd_captured_at"] = iso(timestamp)
                metadata["evidence_level"] = candidate.evidence_level.value
                if candidate.evidence_level == EvidenceLevel.PAGE_REVERIFIED:
                    metadata["last_verified_at"] = iso(timestamp)
                action = "upgraded" if not old_hash else "updated"
            elif evidence_rank(candidate.evidence_level.value) > evidence_rank(
                str(metadata.get("evidence_level", "alert-only"))
            ):
                metadata["evidence_level"] = candidate.evidence_level.value
                metadata["last_verified_at"] = iso(timestamp)
                action = "upgraded"
            if action != "unchanged":
                body = self._refresh_evidence_boundary(
                    body,
                    str(metadata["evidence_level"]),
                    metadata.get("jd_snapshot"),
                    timestamp,
                )
            write_note(path, metadata, body)
            self.mark_stale(str(metadata["job_id"]))
            return WriteResult(action, path, str(metadata["job_id"]))

        job_id, filename = self._job_identity(candidate, canonical_url)
        path = self.root / "jobs/records" / filename
        possible = self._possible_duplicate(candidate)
        snapshot_ref = None
        if candidate.jd_markdown:
            snapshot = self._write_snapshot(job_id, candidate.jd_markdown, timestamp, canonical_url)
            snapshot_ref = _ref(snapshot, self.root)
        metadata: dict[str, Any] = {
            "type": "job-posting",
            "notetoolbar": "CareerOS Job",
            "job_id": job_id,
            "decision_status": "review",
            "evidence_level": candidate.evidence_level.value,
            "title": candidate.title,
            "company": candidate.company,
            "company_ref": company_ref,
            "location": candidate.location,
            "location_raw": candidate.location_raw,
            "matched_location_watches": location_watches,
            "location_match": location_match,
            "matched_company_watches": company_watches,
            "employment_type": candidate.employment_type,
            "job_category": candidate.job_category,
            "work_mode": candidate.work_mode,
            "salary": candidate.salary,
            "visa_sponsorship": candidate.visa_sponsorship,
            "source_platform": candidate.source_platform,
            "source_message_id": candidate.source_message_id,
            "source_received_at": iso(candidate.source_received_at),
            "source_refs": (
                [f"{candidate.source_message_id}:{candidate.lead_index}"]
                if candidate.source_message_id
                else []
            ),
            "external_job_id": external_job_id,
            "discovered_at": iso(timestamp),
            "discovered_week": f"{timestamp.isocalendar().year}-W{timestamp.isocalendar().week:02d}",
            "last_seen_at": iso(timestamp),
            "canonical_url": canonical_url,
            "jd_snapshot": snapshot_ref,
            "jd_hash": jd_hash,
            "assessment_ref": None,
            "qualification_fit": "unknown",
            "opportunity_fit": "unknown",
            "recommendation": "review",
            "possible_duplicate_of": possible,
            "parse_confidence": candidate.parse_confidence,
            "tags": ["career-os/job", f"career-os/source/{candidate.source_platform}"],
        }
        body = self._job_body(candidate)
        write_note(path, metadata, body)
        return WriteResult("created", path, job_id)

    def match_company(self, company: str) -> tuple[str | None, list[str]]:
        needle = normalize_identity(company)
        for path, metadata, _ in self._notes("companies"):
            if metadata.get("type") != "company":
                continue
            aliases = [str(metadata.get("name", "")), *_as_list(metadata.get("aliases"))]
            if needle not in {normalize_identity(alias) for alias in aliases if alias}:
                continue
            company_id = str(metadata.get("company_id") or path.stem)
            watches = [company_id] if metadata.get("watch_status") == "target" else []
            return _ref(path, self.root), watches
        return None, []

    def match_location(
        self, location: str, location_raw: str, jd_markdown: str | None
    ) -> tuple[list[str], str]:
        # Only normalized location fields count. Searching the whole JD would let a
        # company name, tenant reference, or partner mention masquerade as an office.
        explicit_location = "\n".join([location, location_raw]).casefold()
        if normalize_identity(location) in {"", "unknown"} and normalize_identity(
            location_raw
        ) in {"", "unknown"}:
            return [], "unknown"
        matches: list[str] = []
        for path, metadata, _ in self._notes("watches/locations"):
            if metadata.get("type") != "location-watch" or metadata.get("active") is not True:
                continue
            aliases = _as_list(metadata.get("aliases"))
            if any(alias.casefold() in explicit_location for alias in aliases if alias.strip()):
                matches.append(str(metadata.get("watch_id") or path.stem))
        return (matches, "confirmed") if matches else ([], "none")

    def _write_snapshot(
        self, job_id: str, jd_markdown: str, captured_at: datetime, canonical_url: str
    ) -> Path:
        jd_hash = sha256_text(jd_markdown.strip())
        snapshot_dir = self.root / "jobs/snapshots"
        for existing in sorted(snapshot_dir.glob(f"{job_id}-*.md")):
            existing_metadata, _ = read_note(existing)
            if existing_metadata.get("jd_hash") == jd_hash:
                return existing
        base = snapshot_dir / f"{job_id}-{captured_at.date().isoformat()}.md"
        path = base if not base.exists() else snapshot_dir / (
            f"{job_id}-{captured_at.date().isoformat()}-{jd_hash[:8]}.md"
        )
        metadata = {
            "type": "jd-snapshot",
            "job_id": job_id,
            "captured_at": iso(captured_at),
            "canonical_url": canonical_url,
            "jd_hash": jd_hash,
            "tags": ["career-os/jd-snapshot"],
        }
        write_note(path, metadata, f"# JD Snapshot — {job_id}\n\n{jd_markdown.strip()}\n")
        return path

    @staticmethod
    def _job_body(candidate: JobCandidate) -> str:
        evidence = candidate.evidence_level.value
        lines = [
            f"# {candidate.title} — {candidate.company}",
            "",
            "## Evidence boundary",
            "",
            f"- 当前证据等级：`{evidence}`。",
        ]
        if evidence == EvidenceLevel.ALERT_ONLY.value:
            lines.append("- 当前仅有提醒线索；没有完整 JD，不能准备最终申请材料。")
        else:
            lines.append("- 完整 JD 已保存为独立快照；匹配判断仍需引用 Experience Library。")
        lines.extend(
            [
                "",
                "## Extracted facts",
                "",
                f"- Title: {candidate.title}",
                f"- Company: {candidate.company}",
                f"- Location: {candidate.location}",
                f"- Public page: <{canonicalize_url(str(candidate.canonical_url))}>",
            ]
        )
        if candidate.notes:
            lines.extend(["", "## Intake note", "", candidate.notes.strip()])
        lines.extend(["", "## Next action", "", "进行人工复核，并在需要时准备申请。", ""])
        return "\n".join(lines)

    @staticmethod
    def _refresh_evidence_boundary(
        body: str,
        evidence_level: str,
        snapshot_ref: str | None,
        captured_at: datetime,
    ) -> str:
        if "## Evidence boundary" not in body:
            return body
        lines = [
            "## Evidence boundary",
            "",
            f"- 当前证据等级：`{evidence_level}`。",
        ]
        if snapshot_ref:
            lines.append(f"- 完整 JD 已保存于 {snapshot_ref}。")
        if evidence_level == EvidenceLevel.PAGE_REVERIFIED.value:
            lines.append(
                f"- 公开职位页已于 {iso(captured_at)} 重新读取；该记录不证明页面之后仍保持有效。"
            )
        replacement = "\n".join(lines)
        pattern = r"## Evidence boundary\n.*?(?=\n## |\Z)"
        return re.sub(pattern, replacement, body, count=1, flags=re.DOTALL)

    def write_assessment(self, assessment: AssessmentInput) -> WriteResult:
        job_path, job, _ = self.find_job(assessment.job_ref)
        if job.get("evidence_level") == EvidenceLevel.ALERT_ONLY.value or not job.get("jd_hash"):
            raise CareerOSError("alert-only Job cannot produce a Match Assessment")
        job_id = str(job["job_id"])
        for row in assessment.requirements:
            self._experience_records(row.experience_refs, allow_pending=True)
        path = self.root / "assessments" / job_id / "match-assessment.md"
        existed = path.exists()
        metadata = {
            "type": "match-assessment",
            "job": _ref(job_path, self.root),
            "job_id": job_id,
            "jd_hash": job["jd_hash"],
            "experience_revision": self.experience_revision(),
            "qualification_fit": assessment.qualification_fit.value,
            "opportunity_fit": assessment.opportunity_fit.value,
            "recommendation": assessment.recommendation.value,
            "stale": False,
            "generated_at": iso(now_hkt()),
            "tags": ["career-os/assessment"],
        }
        rows = [
            "| JD requirement | Project Experience | Judgment | Rationale |",
            "|---|---|---|---|",
        ]
        for item in assessment.requirements:
            refs = ", ".join(
                f"[[{wikilink_path(ref) or ref}]]" for ref in item.experience_refs
            ) or "—"
            rows.append(
                f"| {escape_cell(item.requirement)} | {escape_cell(refs)} | "
                f"{item.judgment} | {escape_cell(item.rationale)} |"
            )
        risks = "\n".join(f"- {item}" for item in assessment.risks_and_unknowns) or "- 无已记录项。"
        body = (
            f"# Match Assessment — {job['title']}\n\n"
            "## Conclusion\n\n"
            f"{assessment.summary.strip()}\n\n"
            f"- Qualification fit: `{assessment.qualification_fit.value}`\n"
            f"- Opportunity fit: `{assessment.opportunity_fit.value}`\n"
            f"- Recommendation: `{assessment.recommendation.value}`\n\n"
            "## JD requirement → Experience Library\n\n"
            + "\n".join(rows)
            + "\n\n## Risks and unknowns\n\n"
            + risks
            + "\n"
        )
        write_note(path, metadata, body)
        job["assessment_ref"] = _ref(path, self.root)
        job["qualification_fit"] = assessment.qualification_fit.value
        job["opportunity_fit"] = assessment.opportunity_fit.value
        job["recommendation"] = assessment.recommendation.value
        _, job_body = read_note(job_path)
        write_note(job_path, job, job_body)
        return WriteResult("updated" if existed else "created", path, job_id)

    def _evidence_index(self) -> dict[str, tuple[Path, dict[str, Any]]]:
        """Index legacy Career Evidence records for historical application packs."""
        result: dict[str, tuple[Path, dict[str, Any]]] = {}
        for path, metadata, _ in self._notes("profile/evidence"):
            if metadata.get("type") == "career-evidence" and metadata.get("evidence_id"):
                result[str(metadata["evidence_id"])] = (path, metadata)
        return result

    def _experience_records(
        self, refs: list[str], *, allow_pending: bool = False
    ) -> list[tuple[Path, dict[str, Any]]]:
        allowed_types = {
            "project-experience",
            "employment-record",
            "background-profile",
        }
        records: list[tuple[Path, dict[str, Any]]] = []
        seen: set[str] = set()
        for ref in refs:
            raw = wikilink_path(ref) or ref
            path = self.root / raw
            if path.suffix != ".md":
                path = path.with_suffix(".md")
            try:
                path = path.resolve()
                path.relative_to(self.root)
            except ValueError as exc:
                raise CareerOSError(
                    f"Experience reference must stay inside the vault: {ref}"
                ) from exc
            if not path.exists():
                raise CareerOSError(f"Experience record not found: {ref}")
            metadata, _ = read_note(path)
            if metadata.get("type") not in allowed_types:
                raise CareerOSError(f"not an Experience Library record: {ref}")
            if (
                metadata.get("source_status") == "pending-confirmation"
                and not allow_pending
            ):
                raise CareerOSError(
                    f"Experience record is pending confirmation: {ref}"
                )
            key = path.relative_to(self.root).with_suffix("").as_posix()
            if key not in seen:
                seen.add(key)
                records.append((path, metadata))
        return records

    def write_application_pack(self, pack: ApplicationPackInput) -> WriteResult:
        job_path, job, _ = self.find_job(pack.job_ref)
        if job.get("evidence_level") == EvidenceLevel.ALERT_ONLY.value or not job.get("jd_hash"):
            raise CareerOSError("alert-only Job cannot produce an Application Pack")
        assessment_ref = wikilink_path(job.get("assessment_ref"))
        if not assessment_ref:
            raise CareerOSError("Match Assessment is required before preparing an application")
        assessment_path = self.root / f"{assessment_ref}.md"
        assessment, _ = read_note(assessment_path)
        if (
            assessment.get("jd_hash") != job.get("jd_hash")
            or assessment.get("experience_revision") != self.experience_revision()
            or assessment.get("stale") is True
        ):
            raise CareerOSError("Match Assessment is stale")

        experience_records = self._experience_records(pack.source_experiences)
        source_experiences = [
            _ref(path, self.root) for path, _ in experience_records
        ]

        job_id = str(job["job_id"])
        application_id = pack.application_id or f"app-{job_id}"
        folder = self.root / "applications" / application_id
        resume_path = folder / "resume-en.md"
        if resume_path.exists():
            if not pack.expected_existing_resume_sha256:
                raise CareerOSError("resume already exists; expected_existing_resume_sha256 is required")
            if sha256_file(resume_path) != pack.expected_existing_resume_sha256:
                raise CareerOSError("resume changed since it was read; refusing to overwrite")

        resume_meta = {
            "type": "tailored-resume",
            "application_id": application_id,
            "job": _ref(job_path, self.root),
            "jd_hash": job["jd_hash"],
            "experience_revision": self.experience_revision(),
            "source_experiences": source_experiences,
            "stale": False,
            "generated_at": iso(now_hkt()),
            "cssclasses": ["lapis-cv", "careeros-resume"],
            "tags": ["career-os/resume"],
        }
        write_note(resume_path, resume_meta, pack.resume_markdown.strip() + "\n")
        resume_hash = sha256_file(resume_path)

        cover_path: Path | None = None
        should_write_cover = pack.cover_letter_mode == "yes" or (
            pack.cover_letter_mode == "auto" and pack.jd_requires_cover_letter
        )
        if should_write_cover and pack.cover_letter_markdown:
            cover_path = folder / "cover-letter-en.md"
            cover_meta = {
                "type": "cover-letter",
                "application_id": application_id,
                "job": _ref(job_path, self.root),
                "jd_hash": job["jd_hash"],
                "experience_revision": self.experience_revision(),
                "source_experiences": source_experiences,
                "stale": False,
                "generated_at": iso(now_hkt()),
                "tags": ["career-os/cover-letter"],
            }
            if cover_path.exists():
                raise CareerOSError("cover letter already exists; edit it manually or remove it explicitly")
            write_note(cover_path, cover_meta, pack.cover_letter_markdown.strip() + "\n")

        app_path = folder / "application.md"
        app_meta = {
            "type": "application",
            "application_id": application_id,
            "status": "preparing",
            "cssclasses": ["careeros-application"],
            "job": _ref(job_path, self.root),
            "company": job["company"],
            "role": job["title"],
            "created_at": iso(now_hkt()),
            "resume": _ref(resume_path, self.root),
            "resume_sha256": resume_hash,
            "cover_letter": _ref(cover_path, self.root) if cover_path else None,
            "cover_letter_sha256": sha256_file(cover_path) if cover_path else None,
            "cover_letter_mode": pack.cover_letter_mode,
            "jd_requires_cover_letter": pack.jd_requires_cover_letter,
            "source_experiences": source_experiences,
            "submitted_resume": None,
            "submitted_resume_sha256": None,
            "submitted_cover_letter": None,
            "submitted_cover_letter_sha256": None,
            "tags": ["career-os/application"],
        }
        app_body = self._application_body(app_meta, job)
        write_note(app_path, app_meta, app_body)
        return WriteResult("created", app_path, job_id)

    def freeze_application(self, payload: FreezeApplicationInput) -> WriteResult:
        app_path, application, _ = self.find_application(payload.application_ref)
        resume_ref = wikilink_path(application.get("resume"))
        if not resume_ref:
            raise CareerOSError("Application has no tailored resume")
        resume_path = self.root / f"{resume_ref}.md"
        if not resume_path.exists():
            raise CareerOSError("tailored resume file is missing")
        resume_hash = sha256_file(resume_path)
        resume, _ = read_note(resume_path)
        _, job, _ = self.find_job(str(application.get("job")))
        if not self._artifact_is_current(resume, job):
            raise CareerOSError("tailored resume is stale")
        audit_ref = wikilink_path(application.get("claim_audit"))
        if audit_ref:
            audit_path = self.root / f"{audit_ref}.md"
            if not audit_path.exists():
                raise CareerOSError("Claim Audit file is missing")
            audit, _ = read_note(audit_path)
            if (
                audit.get("status") != "pass"
                or audit.get("resume_sha256") != resume_hash
            ):
                raise CareerOSError(
                    "Claim Audit does not cover the current tailored resume"
                )
        else:
            self._experience_records(
                _as_list(application.get("source_experiences"))
            )

        resume_pdf = self._resolve_vault_pdf(payload.resume_pdf)
        cover_ref = wikilink_path(application.get("cover_letter"))
        cover_path = self.root / f"{cover_ref}.md" if cover_ref else None
        if cover_path and not cover_path.exists():
            raise CareerOSError("cover letter file is missing")
        if cover_path and not payload.cover_letter_pdf:
            raise CareerOSError("cover_letter_pdf is required for this Application")
        if not cover_path and payload.cover_letter_pdf:
            raise CareerOSError("cover_letter_pdf supplied but this Application has no cover letter")
        cover_pdf = (
            self._resolve_vault_pdf(payload.cover_letter_pdf)
            if payload.cover_letter_pdf
            else None
        )

        frozen_at = payload.frozen_at or now_hkt()
        application["status"] = "ready"
        application["frozen_at"] = iso(frozen_at)
        application["frozen_resume_markdown"] = _ref(resume_path, self.root)
        application["frozen_resume_markdown_sha256"] = resume_hash
        application["frozen_resume_pdf"] = resume_pdf.relative_to(self.root).as_posix()
        application["frozen_resume_pdf_sha256"] = sha256_file(resume_pdf)
        application["frozen_cover_letter_markdown"] = (
            _ref(cover_path, self.root) if cover_path else None
        )
        application["frozen_cover_letter_markdown_sha256"] = (
            sha256_file(cover_path) if cover_path else None
        )
        application["frozen_cover_letter_pdf"] = (
            cover_pdf.relative_to(self.root).as_posix() if cover_pdf else None
        )
        application["frozen_cover_letter_pdf_sha256"] = (
            sha256_file(cover_pdf) if cover_pdf else None
        )
        application.setdefault("cssclasses", ["careeros-application"])
        body = self._application_body(application, job)
        write_note(app_path, application, body)
        return WriteResult("updated", app_path)

    def _application_body(
        self, application: dict[str, Any], job: dict[str, Any]
    ) -> str:
        status = str(application.get("status", "preparing"))
        ready = status == "ready"
        status_label = "READY · 材料已就绪" if ready else "PREPARING · 材料准备中"
        callout = "application-ready" if ready else "application-preparing"
        status_copy = (
            "本地 Markdown 与 PDF 已冻结，可进入人工复核和投递步骤。"
            if ready
            else "Resume 与 Match Assessment 已生成，PDF 尚未冻结。"
        )
        cover = application.get("cover_letter")
        cover_row = f"{cover} | 已生成" if cover else "— | JD 未要求"
        pdf_path = application.get("frozen_resume_pdf")
        pdf_row = (
            f"[[{pdf_path}|查看 PDF]] | 已冻结"
            if pdf_path
            else "— | 待导出"
        )
        verified_at = job.get("last_verified_at") or job.get("jd_captured_at") or "unknown"
        job_link = (
            f"[[{wikilink_path(application.get('job'))}|{job['title']}]]"
        )
        created_at = str(application.get("created_at", ""))[:10] or "unknown"
        timeline = [f"- {created_at}：创建申请材料草稿。"]
        if application.get("frozen_at"):
            timeline.append(
                f"- {str(application['frozen_at'])[:10]}：冻结本地申请文件并标记为 `ready`。"
            )
        source_refs = _as_list(application.get("source_experiences"))
        source_row = (
            f"{len(source_refs)} 条经历记录 | 已引用"
            if source_refs
            else "旧版 Claim Audit | 历史兼容"
        )
        return (
            f"# Application Pack\n\n"
            f"{job_link} · `{job['company']}`\n\n"
            f"> [!{callout}] {status_label}\n"
            f"> {status_copy}\n"
            f"> CareerOS 没有发送邮件、点击 Apply 或提交表单；"
            "该记录不证明已经完成实际投递。\n\n"
            "## 本次产物\n\n"
            "| 材料 | 打开 | 状态 |\n"
            "|---|---|---|\n"
            f"| Tailored Resume | {application['resume']} | 已生成 |\n"
            f"| Match Assessment | {job['assessment_ref']} | 已完成 |\n"
            f"| Experience Sources | {source_row} |\n"
            f"| Cover Letter | {cover_row} |\n"
            f"| Resume PDF | {pdf_row} |\n\n"
            "## 下一步\n\n"
            f"1. 打开 {application['resume']} 检查措辞和版式。\n"
            f"2. 投递前重新核对职位页面；本地 JD 最近记录时间：`{verified_at}`。\n"
            "3. 由你手动投递；`ready` 不代表 `applied`。\n\n"
            "## 处理记录\n\n"
            + "\n".join(timeline)
            + "\n"
        )

    def _resolve_vault_pdf(self, value: str) -> Path:
        path = Path(value)
        resolved = (path if path.is_absolute() else self.root / path).resolve()
        if not resolved.is_relative_to(self.root):
            raise CareerOSError("frozen PDF must be inside the CareerOS vault")
        if resolved.suffix.casefold() != ".pdf" or not resolved.is_file():
            raise CareerOSError("frozen PDF must be an existing .pdf file")
        return resolved

    def write_review(self, review: ReviewInput) -> WriteResult:
        timestamp = now_hkt()
        identity = sha256_text(
            "\0".join(
                [
                    review.source_platform,
                    review.source_reference or "",
                    str(review.public_url or ""),
                    review.reason,
                ]
            )
        )[:16]
        path = self.root / "jobs/review" / f"{timestamp.date().isoformat()}-{identity}.md"
        if path.exists():
            return WriteResult("unchanged", path)
        metadata = {
            "type": "ingestion-review",
            "review_id": identity,
            "status": "unparsed",
            "source_platform": review.source_platform,
            "reason": review.reason,
            "source_reference": review.source_reference,
            "public_url": canonicalize_url(str(review.public_url)) if review.public_url else None,
            "received_at": iso(timestamp),
            "tags": ["career-os/ingestion-review"],
        }
        body = (
            f"# Needs Review — {timestamp.date().isoformat()}\n\n"
            "## Reason\n\n"
            f"{review.reason}\n\n"
            "## Evidence boundary\n\n"
            "未取得足以创建或升级 Job Posting 的公开事实；该线索没有被静默丢弃。\n"
        )
        if review.notes:
            body += f"\n## Notes\n\n{review.notes.strip()}\n"
        write_note(path, metadata, body)
        return WriteResult("created", path)

    def mark_stale(self, job_id: str | None = None) -> int:
        experience_revision = self.experience_revision()
        evidence_revision = self.evidence_revision()
        count = 0
        for path, metadata, body in self._notes("assessments"):
            if metadata.get("type") != "match-assessment":
                continue
            if job_id and metadata.get("job_id") != job_id:
                continue
            try:
                _, job, _ = self.find_job(str(metadata.get("job_id")))
            except CareerOSError:
                continue
            if metadata.get("experience_revision") is not None:
                revision_stale = (
                    metadata.get("experience_revision") != experience_revision
                )
            else:
                revision_stale = (
                    metadata.get("evidence_revision") != evidence_revision
                )
            stale = metadata.get("jd_hash") != job.get("jd_hash") or revision_stale
            if metadata.get("stale") is not stale:
                metadata["stale"] = stale
                write_note(path, metadata, body)
                count += 1
        for folder in (self.root / "applications").glob("*"):
            if not folder.is_dir():
                continue
            for filename in ("resume-en.md", "cover-letter-en.md"):
                path = folder / filename
                if not path.exists():
                    continue
                metadata, body = read_note(path)
                try:
                    _, job, _ = self.find_job(str(metadata.get("job")))
                except CareerOSError:
                    continue
                if metadata.get("experience_revision") is not None:
                    revision_stale = (
                        metadata.get("experience_revision") != experience_revision
                    )
                else:
                    revision_stale = (
                        metadata.get("evidence_revision") != evidence_revision
                    )
                stale = (
                    metadata.get("jd_hash") != job.get("jd_hash")
                    or revision_stale
                )
                if metadata.get("stale") is not stale:
                    metadata["stale"] = stale
                    write_note(path, metadata, body)
                    count += 1
        return count

    def validate(self) -> list[str]:
        errors: list[str] = []
        seen_ids: dict[str, Path] = {}
        for path, metadata, _ in self._notes("."):
            note_type = metadata.get("type")
            if note_type == "job-posting":
                errors.extend(self._validate_job(path, metadata))
                key = str(metadata.get("job_id", ""))
                if key in seen_ids:
                    errors.append(f"{path}: duplicate job_id also in {seen_ids[key]}")
                seen_ids[key] = path
            elif note_type == "career-evidence":
                if metadata.get("verification_status") not in {
                    "user-asserted",
                    "documented",
                    "pending-confirmation",
                }:
                    errors.append(f"{path}: invalid verification_status")
            elif note_type == "claim-audit":
                if metadata.get("status") != "pass":
                    errors.append(f"{path}: claim audit is not pass")
            elif note_type in {
                "project-experience",
                "employment-record",
                "background-profile",
            }:
                if metadata.get("source_status") not in {
                    "user-asserted",
                    "documented",
                    "pending-confirmation",
                }:
                    errors.append(f"{path}: invalid source_status")
        for path, metadata, body in self._notes("applications"):
            if metadata.get("type") != "tailored-resume":
                continue
            if metadata.get("experience_revision") is not None:
                refs = _as_list(metadata.get("source_experiences"))
                if not refs:
                    errors.append(f"{path}: missing source_experiences")
                    continue
                try:
                    self._experience_records(refs)
                except CareerOSError as exc:
                    errors.append(f"{path}: {exc}")
            else:
                audit = path.parent / "claim-audit.md"
                if not audit.exists():
                    errors.append(f"{path}: missing legacy claim-audit.md")
                    continue
                audit_metadata, _ = read_note(audit)
                if audit_metadata.get("resume_sha256") != sha256_file(path):
                    errors.append(f"{path}: legacy Claim Audit hash does not match resume")
        self.mark_stale()
        return errors

    @staticmethod
    def _validate_job(path: Path, metadata: dict[str, Any]) -> list[str]:
        errors: list[str] = []
        required = {
            "job_id",
            "decision_status",
            "evidence_level",
            "title",
            "company",
            "canonical_url",
            "recommendation",
        }
        for key in sorted(required):
            if not metadata.get(key):
                errors.append(f"{path}: missing {key}")
        if metadata.get("decision_status") not in {"review", "shortlisted", "skipped", "expired"}:
            errors.append(f"{path}: invalid decision_status")
        level = metadata.get("evidence_level")
        if level not in {"alert-only", "jd-snapshot", "page-reverified"}:
            errors.append(f"{path}: invalid evidence_level")
        if level != "alert-only":
            snapshot = wikilink_path(metadata.get("jd_snapshot"))
            if not snapshot:
                errors.append(f"{path}: evidence level requires jd_snapshot")
        try:
            canonicalize_url(str(metadata.get("canonical_url", "")))
        except CareerOSError as exc:
            errors.append(f"{path}: {exc}")
        return errors


def escape_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", "<br>")


def normalize_identity(value: str) -> str:
    return re.sub(r"[^a-z0-9\u3400-\u9fff]+", "", value.casefold())


def external_id_from_url(source_platform: str, url: str) -> str | None:
    patterns = {
        "jobsdb": r"/job/(\d+)(?:$|[/?#])",
        "linkedin": r"/jobs/view/(\d+)(?:$|[/?#])",
    }
    pattern = patterns.get(source_platform)
    match = re.search(pattern, url) if pattern else None
    return match.group(1) if match else None


def evidence_rank(level: str) -> int:
    return {"alert-only": 0, "jd-snapshot": 1, "page-reverified": 2}.get(level, -1)


def export_schemas(target: Path) -> None:
    from .models import (
        ApplicationPackInput,
        AssessmentInput,
        FreezeApplicationInput,
        JobCandidate,
        ReviewInput,
    )

    target.mkdir(parents=True, exist_ok=True)
    for name, model in {
        "job-candidate.schema.json": JobCandidate,
        "assessment.schema.json": AssessmentInput,
        "application-pack.schema.json": ApplicationPackInput,
        "freeze-application.schema.json": FreezeApplicationInput,
        "review.schema.json": ReviewInput,
    }.items():
        text = json.dumps(model.model_json_schema(), ensure_ascii=False, indent=2) + "\n"
        atomic_write(target / name, text)


def write_action_request(kind: str, output: Path, stdin_text: str, root: Path) -> None:
    lines = stdin_text.splitlines()
    payload: dict[str, Any] = {"kind": kind}
    if kind == "manual-ingest":
        if not lines or not lines[0].strip():
            raise CareerOSError("the first stdin line must be a job URL")
        url = lines[0].strip()
        if len(url) > 2048 or any(ord(char) < 32 for char in url):
            raise CareerOSError("invalid or overlong URL")
        payload["url"] = canonicalize_url(url)
        note = "\n".join(lines[1:]).strip()
        if len(note) > 4000:
            raise CareerOSError("note exceeds 4000 characters")
        payload["note"] = note or None
    elif kind == "prepare-application":
        if not lines or not lines[0].strip():
            raise CareerOSError("the first stdin line must be the active Job Note path")
        active = Path(lines[0].strip())
        if active.is_absolute():
            try:
                active = active.resolve().relative_to(root.resolve())
            except ValueError as exc:
                raise CareerOSError("Job Note must be inside the CareerOS vault") from exc
        direct = (root / active).resolve()
        if direct.suffix != ".md" or not direct.is_relative_to(root.resolve()) or not direct.exists():
            raise CareerOSError("active file is not an existing Markdown note in CareerOS")
        metadata, _ = read_note(direct)
        if metadata.get("type") != "job-posting":
            raise CareerOSError("active note is not a Job Posting")
        cover = lines[1].strip().lower() if len(lines) > 1 and lines[1].strip() else "auto"
        if cover not in {"auto", "yes", "no"}:
            raise CareerOSError("cover letter mode must be auto, yes, or no")
        payload["job_ref"] = active.with_suffix("").as_posix()
        payload["cover_letter_mode"] = cover
    elif kind == "gmail-sync":
        payload["query"] = "label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash"
        payload["max_search_results"] = 20
        payload["max_page_reads"] = 10
        payload["read_only"] = True
    else:
        raise CareerOSError(f"unknown action request kind: {kind}")
    output.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(output, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
