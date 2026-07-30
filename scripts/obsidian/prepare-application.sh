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

RUN_DIR=$(mktemp -d "$RUNTIME_DIR/prepare-application.XXXXXX")
REQUEST_FILE="$RUN_DIR/request.json"
LOG_FILE="$RUN_DIR/codex.jsonl"
RESULT_FILE="$RUN_DIR/result.txt"

open_application() {
  local relative_path=$1
  local absolute_path="$CAREEROS_ROOT/$relative_path"
  local encoded_path
  encoded_path=$(uv run python -c \
    'import sys; from urllib.parse import quote; print(quote(sys.argv[1], safe=""))' \
    "$absolute_path")
  open "obsidian://open?path=$encoded_path" >/dev/null 2>&1 || true
}

cd "$CAREEROS_ROOT"
if ! uv run careeros make-request --kind prepare-application --output "$REQUEST_FILE" >/dev/null; then
  print -r -- "准备失败：请从一个 Job Posting 笔记触发"
  exit 2
fi

print -r -- "正在检查当前职位与现有申请材料…"

if APPLICATION_PATH=$(uv run careeros find-current-application --input "$REQUEST_FILE"); then
  print -r -- "✓ 已有未标记 stale 的本地申请包，本次没有重新调用 Codex 或改写材料。"
  print -r -- "正在打开：$APPLICATION_PATH"
  open_application "$APPLICATION_PATH"
  exit 0
fi

print -r -- "1/3 没有可直接复用的申请包，Codex 正在读取 JD、经历与证据…"

set -o pipefail
if codex -a never exec \
  --ephemeral \
  --sandbox workspace-write \
  --cd "$CAREEROS_ROOT" \
  --json \
  --output-last-message "$RESULT_FILE" \
  "Use \$careeros-prepare-application to process the fixed request file ${REQUEST_FILE#$CAREEROS_ROOT/}. Do not apply or send anything. Return only a concise result containing the Application path." \
  2>&1 | tee "$LOG_FILE" | uv run python scripts/obsidian/codex-progress.py; then
  if APPLICATION_PATH=$(uv run careeros find-current-application --input "$REQUEST_FILE"); then
    print -r -- "3/3 ✓ 申请材料已准备完成，正在打开结果页。"
    open_application "$APPLICATION_PATH"
  else
    print -r -- "3/3 ✓ 处理完成：$(tr '\n' ' ' < "$RESULT_FILE")"
  fi
else
  print -r -- "准备失败；详细日志：${LOG_FILE#$CAREEROS_ROOT/}"
  exit 1
fi
