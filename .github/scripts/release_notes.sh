#!/usr/bin/env bash
# Print the release notes for a published mirror release.
# Expects VERSION, CODE, SHA, APK_URL and optionally LAST_MODIFIED /
# CONTENT_LENGTH / APK_PACKAGE in the environment.
set -euo pipefail

: "${VERSION:?VERSION is required}"
: "${CODE:?CODE is required}"
: "${SHA:?SHA is required}"

cat <<EOF
Community mirror of Battery Guru, published automatically.

versionName: ${VERSION}
versionCode: ${CODE}
package: ${APK_PACKAGE}
sha256: ${SHA}
sourceUrl: ${APK_URL}
sourceLastModified: ${LAST_MODIFIED}
sourceContentLength: ${CONTENT_LENGTH}

Unofficial mirror, not affiliated with the Battery Guru developer.
EOF
