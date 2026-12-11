#!/usr/bin/env bash
# Print the release notes for a published mirror release.
# Expects SHA in the environment; LAST_MODIFIED is optional.
# versionName/versionCode live in the asset filename, the source URL in README.
set -euo pipefail

: "${SHA:?SHA is required}"

cat <<EOF
Community mirror of Battery Guru, published automatically.
Unofficial, not affiliated with the developer.

sha256: ${SHA}
sourceLastModified: ${LAST_MODIFIED:-}
EOF
