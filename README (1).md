# TFD Offline — English Edition

![Platform](https://img.shields.io/badge/platform-Windows%20x64-0078D4)
![Language](https://img.shields.io/badge/language-English-blue)
![Upstream](https://img.shields.io/badge/upstream-v0.5.1-orange)
![Status](https://img.shields.io/badge/status-Source%20preview-yellow)

An unofficial English localization of [TFD Offline](https://github.com/Auth3r/TFD-offline), a community game-preservation project for **The First Descendant**.

This edition translates the Windows launcher, advanced dialogs, local backend messages, utilities, and documentation from Simplified Chinese into English while retaining the original project structure and compatibility identifiers.

> **Development preview:** This repository contains localized source code, not a verified English binary release. Rebuild the included programs on Windows before use. Full Windows runtime and gameplay testing remain pending.

## Features

- English desktop launcher with the existing dark-themed interface.
- Game launch controls, environment configuration, and preflight checks.
- Save management, legacy save imports, and independent save copies.
- English advanced dialogs, settings, runtime logs, and error messages.
- Local Python backend and translated editor and diagnostic strings.
- English updater and publisher interfaces.
- PowerShell build and verification script.
- English technical documentation and changelog summary.

Multiplayer remains disabled in the upstream baseline. This edition does not introduce new gameplay features or translate the game client itself. Existing English name lookup is preferred where available; missing external catalogs may affect item names.

## Compatibility

| Component | Requirement / baseline |
| --- | --- |
| Operating system | Windows x64 |
| Desktop framework | .NET Framework 4.8 or newer, with MSBuild and C# compiler |
| Python runtime | CPython 3.14.2 x64 |
| Upstream version | 0.5.1 |
| Upstream build | 20261203.8 |
| Target game client | 1.4.10.773919 |
| Steam build | 26892955 |
| Interface language | English |

The matching game files and external runtime assets are not included. See [external-assets.json](backend/external-assets.json) and [requirements-runtime.txt](requirements-runtime.txt) for runtime requirements.

## Installation and building

1. Download this repository using **Code → Download ZIP**, or obtain a copy of the localized source.
2. Extract the entire project to a local folder.
3. Open PowerShell in the extracted project directory.
4. Run the build script:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Build-English.ps1
```

The script builds the launcher, updater, and publisher, records assembly information and SHA-256 hashes, and updates the local component manifest.

| Program | Output |
| --- | --- |
| Desktop launcher | `app/bin/GPW.Client.exe` |
| Updater | `updater/TFD.Updater.exe` |
| Publisher | `publisher/bin/TFD.Publish.exe` |

The executables originally included in the source archive are not the rebuilt English executables.

## Getting started

After building successfully, open the launcher:

```powershell
Start-Process .\app\bin\GPW.Client.exe
```

In the launcher, configure your matching game installation and save directory, supply the required runtime resources, and run the preflight check. Resolve missing dependencies before starting a session. Back up existing saves before importing or changing environments.

Legacy save imports support selecting an existing `characters.sqlite3` file and creating an independent copy. The original save is retained; program rollback does not roll back save data.

## Testing

Build and run the desktop self-test, screenshot check, and updater test fixtures:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Build-English.ps1 -Verify
```

With the required Python runtime and dependencies available, include the Python regression tests:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Build-English.ps1 -Verify -PythonTests
```

Build and verification reports are written under `app/bin/temp/English-verification-*`.

### Localization verification status

| Check | Result |
| --- | --- |
| Repository integrity | Passed — 397 registered files |
| Python syntax | Passed — 231 files |
| JavaScript syntax | Passed — 60 files |
| Remaining Chinese source text | 18 retained lines for attribution, compatibility paths, and test fixtures |
| Full Python regression suite | Incomplete — timeout and platform-specific errors |
| Windows compilation | Pending |
| Windows UI and live runtime | Pending |

See [LOCALIZATION.md](LOCALIZATION.md) for the full verification record. Static checks do not establish successful Windows compilation or runtime compatibility.

## Project structure

```text
app/                  Windows desktop launcher
adapter/              Python desktop adapter
backend/              Local backend and external asset manifest
config/               Example configuration
updater/              Standalone updater
publisher/            Release publishing tools
updates/              Shared release identity and update code
tests/                Regression tests
tools/                Repository validation utilities
Build-English.ps1     Windows build and verification script
LOCALIZATION.md       Localization and verification record
CHANGELOG.md          English changelog summary
NOTICE.md             Attribution and distribution notice
```

## Updates

The English edition is independently modified source and is not an upstream signed release. Upstream updates may overwrite English changes or reject modified components. Review the release notes and preserve your local configuration and save backups before updating.

## Contributing and reporting issues

Translation corrections, layout improvements, and reproducible build or runtime fixes are welcome. When reporting an issue, include the project build, Windows version, reproduction steps, expected behavior, and relevant sanitized logs or screenshots. Do not publish private saves, account databases, credentials, or signing keys.

Additional documentation: [Member guide](TEAM.md) · [Changelog](CHANGELOG.md) · [Localization](LOCALIZATION.md) · [Original historical changelog](CHANGELOG.upstream.zh.md)

## Credits and distribution

- Original source author: 呵
- Upstream maintainer: 狗屁王
- Upstream contributors: 星*空, ~
- Upstream repository: [Auth3r/TFD-offline](https://github.com/Auth3r/TFD-offline)

The upstream project is distributed free of charge. Its original notice prohibits unauthorized commercial resale, paid distribution, and paid bundling. Public source availability does not itself grant a new open-source license or permission to redistribute third-party materials. Preserve original notices, credits, and applicable licenses; confirm redistribution permission before publishing a modified copy.

This is an unofficial community project and is not affiliated with or endorsed by the official game developers. Game assets are not included. See [NOTICE.md](NOTICE.md) for details.
