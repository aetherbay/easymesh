#!/usr/bin/env bash
set -euo pipefail

SUB_API="${1:-http://127.0.0.1:13001/sub/api}"
PROFILE="${2:-desktop}"
TMP_YAML="/tmp/proxy-hub-verify-${PROFILE}.yaml"

echo "==> [proxy-hub] 1. Pulling generated profile: ${SUB_API}/file/${PROFILE}"
curl -fsS --max-time 20 "${SUB_API}/file/${PROFILE}" -o "$TMP_YAML"
BYTES=$(wc -c < "$TMP_YAML" | tr -d ' ')
echo "  [OK] Downloaded ${BYTES} bytes"

if command -v mihomo >/dev/null 2>&1; then
  echo "==> [proxy-hub] 2. Running mihomo -t syntax validation..."
  mihomo -t -f "$TMP_YAML"
  echo "  [OK] Mihomo config syntax valid"
else
  echo "  [INFO] mihomo binary not in PATH; skipping mihomo -t check"
fi

echo "==> [proxy-hub] 3. Testing outbound connectivity (generate_204)..."
CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 6 "https://www.gstatic.com/generate_204" || true)
echo "  [INFO] Outbound HTTP status: ${CODE}"
rm -f "$TMP_YAML"
echo "==> proxy-hub verification complete."
