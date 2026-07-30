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

RUN_DIR=$(mktemp -d "$RUNTIME_DIR/manual-ingest.XXXXXX")
REQUEST_FILE="$RUN_DIR/request.json"
LOG_FILE="$RUN_DIR/codex.jsonl"
RESULT_FILE="$RUN_DIR/result.txt"

cd "$CAREEROS_ROOT"
if ! uv run careeros make-request --kind manual-ingest --output "$REQUEST_FILE"; then
  print -r -- "收录失败：请输入有效的 http/https 职位链接"
  exit 2
fi

if codex -a never exec \
  --ephemeral \
  --sandbox workspace-write \
  --cd "$CAREEROS_ROOT" \
  --json \
  --output-last-message "$RESULT_FILE" \
  "Use \$careeros-ingest to process the fixed request file ${REQUEST_FILE#$CAREEROS_ROOT/}. Return only a concise result containing the persisted Job or Needs Review path." \
  >"$LOG_FILE" 2>&1; then
  print -r -- "收录完成：$(tr '\n' ' ' < "$RESULT_FILE")"
else
  REVIEW_RESULT=$(uv run careeros review-from-request --input "$REQUEST_FILE" 2>/dev/null || true)
  print -r -- "收录失败，已进入 Needs Review：$REVIEW_RESULT；日志：${LOG_FILE#$CAREEROS_ROOT/}"
  exit 1
fi
