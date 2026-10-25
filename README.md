# Battery Guru Community Releases (Unofficial Mirror)

An automatic APK mirror for [Battery Guru](https://paget96projects.com/applications/batteryguru) (Community Version) to track updates via [Obtainium](https://github.com/ImranR98/Obtainium).

## Why This Exists

The developer distributes APKs via a static direct link with no version in the URL and no `ETag`/`Last-Modified` headers (Cloudflare serves the file dynamically). This causes:

- Obtainium cannot reliably track updates via the Direct APK Link source
- Pseudo-versioning via file hash (`Partial APK Hash`) produces false "update available" triggers when the version hasn't changed
- The installed version is only visible as `OS Installed x.x.x.x` without any real link to the source

This repository solves the problem: GitHub Actions periodically downloads the APK, extracts the actual `versionName`/`versionCode` from `AndroidManifest.xml`, and publishes a GitHub Release only when a new version is detected. Obtainium connects to this repo as a regular **GitHub source** — versions are compared by release tags, without hashes and without false updates.

## How It Works

1. check-update workflow runs on a schedule (every 6 hours)
2. Downloads the APK from [official source](https://paget96projects.com/api/static/uploads/battery_guru/battery-guru.apk)
3. Uses [androguard](https://github.com/androguard/androguard) to read `versionName` and `versionCode` from the APK's binary manifest
4. Checks if a release with that tag (`versionName`) already exists
5. If the version is new — creates a GitHub Release tagged with `versionName` and attaches the APK (named `battery-guru-<version>-<versionCode>-community.apk`); `versionCode` is included in the APK filename for reference
6. **Cleans up old releases**: all previous releases and their tags are deleted, keeping only the latest version. This prevents tag clutter and ensures Obtainium always points to the most recent release.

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
