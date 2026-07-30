#!/bin/zsh
set -eu

SCRIPT_DIR=${0:A:h}
CAREEROS_ROOT=${SCRIPT_DIR:h:h}
RUNTIME_DIR="$CAREEROS_ROOT/runtime"
LOCK_DIR="$RUNTIME_DIR/careeros-task.lock"

mkdir -p "$RUNTIME_DIR"
if ! mkdir "$LOCK_DIR" 2>/dev/null; then
  print -r -- "已有 CareerOS 任务运行中"
  exit 75
fi
trap 'rmdir "$LOCK_DIR" 2>/dev/null || true' EXIT INT TERM

RUN_DIR=$(mktemp -d "$RUNTIME_DIR/gmail-weekly.XXXXXX")
REQUEST_FILE="$RUN_DIR/request.json"
LOG_FILE="$RUN_DIR/codex.jsonl"
RESULT_FILE="$RUN_DIR/result.txt"

cd "$CAREEROS_ROOT"
uv run careeros make-request --kind gmail-sync --output "$REQUEST_FILE" </dev/null

if codex -a never exec \
  --ephemeral \
  --sandbox workspace-write \
  --cd "$CAREEROS_ROOT" \
  --json \
  --output-last-message "$RESULT_FILE" \
  "Use \$careeros-ingest to run the weekly read-only Gmail sync described by ${REQUEST_FILE#$CAREEROS_ROOT/}. Search first, batch-read only shortlisted alerts, and keep blocked pages alert-only. Return the Weekly Ingestion Brief path." \
  >"$LOG_FILE" 2>&1; then
  print -r -- "Gmail 同步完成：$(tr '\n' ' ' < "$RESULT_FILE")"
else
  print -r -- "Gmail 同步失败；详细日志：${LOG_FILE#$CAREEROS_ROOT/}"
  exit 1
fi
