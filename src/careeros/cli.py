from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pydantic import ValidationError

from .models import (
    ApplicationPackInput,
    AssessmentInput,
    FreezeApplicationInput,
    JobCandidate,
    ReviewInput,
)
from .service import CareerOSError, Vault, export_schemas, load_json, write_action_request


def root_from(value: str | None) -> Path:
    return Path(value or ".").resolve()


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(prog="careeros")
    result.add_argument("--root", help="CareerOS vault root; defaults to current directory")
    commands = result.add_subparsers(dest="command", required=True)
    for name in (
        "write-job",
        "write-assessment",
        "write-application-pack",
        "freeze-application",
        "write-review",
        "review-from-request",
        "find-current-application",
    ):
        command = commands.add_parser(name)
        command.add_argument("--input", type=Path, required=True)
    commands.add_parser("validate")
    commands.add_parser("init")
    export = commands.add_parser("export-schemas")
    export.add_argument("--output", type=Path, default=Path("schemas"))
    request = commands.add_parser("make-request")
    request.add_argument(
        "--kind",
        required=True,
        choices=("manual-ingest", "prepare-application", "gmail-sync"),
    )
    request.add_argument("--output", type=Path, required=True)
    return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    root = root_from(args.root)
    vault = Vault(root)
    try:
        if args.command == "write-job":
            result = vault.write_job(JobCandidate.model_validate(load_json(args.input)))
            print(result.json(root))
        elif args.command == "write-assessment":
            result = vault.write_assessment(AssessmentInput.model_validate(load_json(args.input)))
            print(result.json(root))
        elif args.command == "write-application-pack":
            result = vault.write_application_pack(
                ApplicationPackInput.model_validate(load_json(args.input))
            )
            print(result.json(root))
        elif args.command == "freeze-application":
            result = vault.freeze_application(
                FreezeApplicationInput.model_validate(load_json(args.input))
            )
            print(result.json(root))
        elif args.command == "write-review":
            result = vault.write_review(ReviewInput.model_validate(load_json(args.input)))
            print(result.json(root))
        elif args.command == "review-from-request":
            request = load_json(args.input)
            result = vault.write_review(
                ReviewInput.model_validate(
                    {
                        "source_platform": "manual",
                        "reason": "Codex page ingestion did not complete; manual review required",
                        "public_url": request.get("url"),
                        "notes": request.get("note"),
                    }
                )
            )
            print(result.json(root))
        elif args.command == "find-current-application":
            request = load_json(args.input)
            if request.get("kind") != "prepare-application" or not request.get("job_ref"):
                raise CareerOSError("not a prepare-application request")
            path = vault.find_current_application(
                str(request["job_ref"]),
                str(request.get("cover_letter_mode", "auto")),
            )
            if path is None:
                return 3
            print(path.relative_to(root).as_posix())
        elif args.command == "validate":
            errors = vault.validate()
            if errors:
                for error in errors:
                    print(error, file=sys.stderr)
                return 1
            print(json.dumps({"status": "ok"}, ensure_ascii=False))
        elif args.command == "init":
            created = vault.initialize()
            print(
                json.dumps(
                    {"status": "ok", "created": created},
                    ensure_ascii=False,
                )
            )
        elif args.command == "export-schemas":
            output = args.output if args.output.is_absolute() else root / args.output
            export_schemas(output)
            print(json.dumps({"output": str(output)}, ensure_ascii=False))
        elif args.command == "make-request":
            output = args.output if args.output.is_absolute() else root / args.output
            write_action_request(args.kind, output, sys.stdin.read(), root)
            print(json.dumps({"output": str(output)}, ensure_ascii=False))
    except (CareerOSError, ValidationError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
