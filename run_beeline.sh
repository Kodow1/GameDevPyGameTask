#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)

if ! command -v beeline >/dev/null 2>&1; then
  echo "beeline not found in PATH. Please run this on a host with Hive beeline." >&2
  exit 1
fi

# Adjust JDBC URL, user, and password as appropriate for your HiveServer2
JDBC_URL=${JDBC_URL:-"jdbc:hive2://localhost:10000/default"}
HIVE_USER=${HIVE_USER:-""}
HIVE_PASS=${HIVE_PASS:-""}

OUT_FILE="$SCRIPT_DIR/solution3.txt"

set -x
beeline -u "$JDBC_URL" ${HIVE_USER:+-n "$HIVE_USER"} ${HIVE_PASS:+-p "$HIVE_PASS"} -f "$SCRIPT_DIR/solution3.hql" | tee "$OUT_FILE"

echo "Saved report to $OUT_FILE"

