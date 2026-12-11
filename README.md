# Battery Guru Community Releases (Unofficial Mirror)

An automatic APK mirror for [Battery Guru](https://paget96projects.com/applications/batteryguru) (Community Version) to track updates via [Obtainium](https://github.com/ImranR98/Obtainium).

## Why This Exists

The developer distributes APKs via a static direct link with no version in the URL and no `ETag`/`Last-Modified` headers (Cloudflare serves the file dynamically). This causes:

- Obtainium cannot reliably track updates via the Direct APK Link source
- Pseudo-versioning via file hash (`Partial APK Hash`) produces false "update available" triggers when the version hasn't changed
- The installed version is only visible as `OS Installed x.x.x.x` without any real link to the source

This repository solves the problem: GitHub Actions periodically downloads the APK, extracts the actual `versionName`/`versionCode` from `AndroidManifest.xml`, and publishes a GitHub Release only when a new version is detected. Obtainium connects to this repo as a regular **GitHub source** — versions are compared by release tags, without hashes and without false updates.

## How It Works

1. check-update workflow runs on a schedule (every 6 hours, plus one daily run that always re-checks)
2. First it asks the source for `Last-Modified`/`Content-Length`. If the file has not changed since the last verified release, the run ends there — no APK download
3. Otherwise it downloads the APK from the [official source](https://paget96projects.com/api/static/uploads/battery_guru/battery-guru.apk) and checks that it is a real, intact APK (zip integrity, `AndroidManifest.xml`, expected package id) before anything is published
4. Uses [androguard](https://github.com/androguard/androguard) (pinned version) to read `versionName` and `versionCode` from the APK's binary manifest, and validates both before using them
5. Compares against the existing release: a new `versionName` creates a release, a higher `versionCode` under the same `versionName` replaces the asset of the existing release, and an unchanged build is skipped
6. A new release is tagged with `versionName` and the APK is attached as `battery-guru-<version>-<versionCode>-community.apk`; the release notes record `versionCode`, package id, sha256 and the source's last modification time
7. **Cleans up old releases**: after publishing a new version, all previous releases and their tags are deleted, keeping only the latest. This prevents tag clutter and ensures Obtainium always points to the most recent release.

## Connecting in Obtainium

1. Add app → **App Source URL**:
   ```
   https://github.com/Merennor/battery-guru-releases
   ```
2. Source will be auto-detected as **GitHub**
3. Versions will be compared by release tags (`versionName` like `2.5.0.5`) — reliably, with no false updates

## Limitations

- **This is an unofficial mirror, not affiliated with the Battery Guru developer (paget96)**
- Functionality depends on the source URL being accessible and on the APK structure not changing so much that androguard can no longer parse the manifest
