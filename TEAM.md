# Member Preparation and Maintenance

The upstream stable release is 0.5.1 / Build 20261203.8 / stable, using the backend and client bridges from preview.7. It retains 30 native modules and 287 code signatures. See CHANGELOG.md for fixes and acceptance scope. This local English edition is a modified source candidate, not that signed upstream binary release.

The mainline uses a Python backend, WinForms/.NET Framework 4.8 desktop interface and standalone updater. The only version source is `updates/ReleaseIdentity.cs`. The old Rust core, old account paths and old CMD regressions are no longer the entry points for this version.

Previous 0.3.3 / Build 20261202.3 / stable baseline: after the user confirmed community reports that Erosion preview.2 worked, it became stable. Its 17 modules, 141 code signatures and gameplay bytes were retained; only the independent legacy import patch was merged. Withdrawn preview.1 assets and failure logs remain preserved. Explicitly selecting and confirming an old save imports a separate copy, retaining original account ID, credential record and progress; the v2 selection receipt truthfully records that the old password was not verified. Existing v1 remains readable. Rolling a v2 copy back to an unsupported old program may temporarily make it unreadable; reinstall 0.3.3 to resume reading without data rollback. Community reports, import, signed installation and backend preflight are recorded separately; no additional local gameplay test is claimed.

Retain nickname-compatible save loading without integrating the independent GM utility. Continue verifying account UID, creation record, schema, directory and original import evidence.

Continue using your isolated accounts, client cache and native flows. Do not change the global clock, bypass eligibility or fabricate bosses or rewards. Historical pending-verification notes in the frozen backend are not retroactively rewritten; current acceptance is governed by the specific changelog scope. Test packages retain full stable predecessor digests so stable installation and program rollback can verify origins. Program rollback does not roll back personal data.

Ordinary members obtain reviewed full programs from GitHub Releases and supply matching game files. Source developers prepare external runtime assets as instructed in the README. Do not copy maintainer directories, original saves, caches or runtime environments into Git. Dependencies are governed by actual adapter checks and `requirements-runtime.txt`.

Launching requires your own valid configuration and compatible progress. The window opens without configuration; selecting saves and viewing settings do not depend on the environment wizard. Preparing a new save in an empty directory, using an existing independent test copy and importing a legacy save are distinct operations. Never silently substitute a source or overwrite an existing database.

When adding source files, first update `repository-files.json`. The exact per-file allowlist and generated ignore rules govern membership. The 8 MiB per-file and 16 MiB tree limits are limits, not permission to copy assets. Large resources are recorded with precise digests in `backend/external-assets.json` and supplied by full releases.

Build only into this source candidate's `app/bin`, `updater/bin` and `publisher/bin`. The two registered program paths are `app/bin/GPW.Client.exe` and `updater/TFD.Updater.exe`. The maintainer explicitly integrates builds after recording their digests; temporary test EXEs are not delivery artifacts. For the English candidate, use `Build-English.ps1` to compile locally.

Never commit release private keys, GitHub credentials or personal `*.local.xml` files. Publish only the reviewed main and release tag, not mirrored old history or other refs. Retain the free-distribution and no-commercialization notice, original author and contributor credits, and all original third-party licenses.
