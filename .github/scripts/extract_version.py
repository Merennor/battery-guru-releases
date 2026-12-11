#!/usr/bin/env python3
"""Validate a downloaded APK, read its versionName/versionCode and expose them
as GitHub step outputs.

The download is verified first so an HTML error page or a truncated file fails
with a readable message instead of an androguard traceback. Every value is
validated before it is written, so a broken source can never produce an empty
release tag.

Usage: extract_version.py [path/to.apk]
Environment: APK_PACKAGE (expected package id), GITHUB_OUTPUT (optional).
"""

import os
import re
import sys
import zipfile

from androguard.core.apk import APK

try:  # androguard logs every parsed header at DEBUG and drowns the workflow log
    from loguru import logger

    logger.remove()
except ImportError:
    pass

# The real APK is ~16 MB; anything this small is an error page or a stub.
MIN_APK_BYTES = 1_000_000


def fail(message):
    raise SystemExit(f"error: {message}")


def verify_archive(path):
    try:
        size = os.path.getsize(path)
    except OSError as exc:
        fail(f"cannot read {path}: {exc}")
    if size < MIN_APK_BYTES:
        fail(f"{path} is implausibly small ({size} bytes) - probably an error page")

    try:
        with zipfile.ZipFile(path) as archive:
            corrupt = archive.testzip()
            has_manifest = "AndroidManifest.xml" in archive.namelist()
    except zipfile.BadZipFile as exc:
        fail(f"{path} is not a valid apk/zip archive: {exc}")

    if corrupt is not None:
        fail(f"{path} is corrupt at entry {corrupt!r}")
    if not has_manifest:
        fail(f"{path} has no AndroidManifest.xml")

    return size


def main():
    apk_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("APK_FILE", "battery-guru.apk")
    expected_package = os.environ.get("APK_PACKAGE", "")

    size = verify_archive(apk_path)

    apk = APK(apk_path)
    package = apk.get_package()
    version_name = apk.get_androidversion_name()
    version_code = apk.get_androidversion_code()

    if expected_package and package != expected_package:
        fail(f"unexpected package {package!r}, expected {expected_package!r}")
    if not re.fullmatch(r"\d+(\.\d+)+", version_name or ""):
        fail(f"unusable versionName: {version_name!r}")
    if not re.fullmatch(r"\d+", version_code or ""):
        fail(f"unusable versionCode: {version_code!r}")

    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as fh:
            fh.write(f"version_name={version_name}\n")
            fh.write(f"version_code={version_code}\n")

    print(f"package={package} versionName={version_name} versionCode={version_code} ({size} bytes)")


if __name__ == "__main__":
    main()
