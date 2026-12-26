# qing-releases

Public release catalog for **Qing Audio** products using the Vibe Access
`git_release` releasing method (`hobbist` edition: anonymous public index
pointing at GitHub Release assets with SHA-256 verification).

## Files

- `index.json` — Vibe Access v1 catalog index (`schemaVersion: 1`, `edition: "hobbist"`).
  Every artifact references its GitHub Release via `sources[]` with
  `"kind": "git_release"` and `"auto_install": true`, pinned by exact byte
  `size` and lowercase hex `sha256`.
- `.github/workflows/validate.yml` — CI workflow that validates `index.json`
  on push and pull requests.

## Included products

| Product ID | Repository | Stable tag |
| --- | --- | --- |
| `com.qingaudio.qqmanager` | `Qing-Audio/QQManager-Release` | `v1.0.36` |
| `com.qingaudio.qqhost` | `Qing-Audio/QQHost-Release` | `v1.5.26` |
| `com.qingaudio.supercompression` | `Qing-Audio/QQ-Super-Compression-Series-Release` | `v1.5.13` |
| `com.qingaudio.chainscope` | `Qing-Audio/Plugin-Nurse-QQ-ChainScope-Release` | `v1.8.47` |
| `com.qingaudio.qqdaddy` | `Qing-Audio/QQ-Daddy-Release` | `v1.4.40` *(private repo; draft with assets)* |
| `com.qingaudio.qqdaddy.slim` | `Qing-Audio/qq-daddy-slim-release` | `v0.1.0` *(macOS arm64/x64, Windows x64)* |
| `com.qingaudio.qingaccess` | `Qing-Audio/qing-access-release` | `rolling` *(macOS arm64, Windows x64 setup/portable)* |

> Note: `Qing-Audio/QQ-Daddy-Release` is currently private and releases newer
> than `v1.4.40` (up to `v1.5.15`) have no uploaded GitHub Release assets.
> Anonymous downloads in `qing-access` require making the repo public and
> attaching release assets to a published tag.

## Updating a release

1. Update the product's `channels.stable` entry (`version`, `releasedAt`, `notes`,
   `artifacts.<platform>.size`, `sha256`, and `sources[].tag` / `asset`).
2. Verify `sha256` matches the digest published on GitHub Releases (64-char
   lowercase hex).
3. Update `generatedAt` and commit/push.

> Note: `exe-silent` entries currently have empty `args: []` placeholders.
> Populate the exact silent-install flags for each Windows installer before
> enabling unattended installs.
