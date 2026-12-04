# TFD Offline - English source localization

Base: upstream 0.5.1 / 20261203.8, using the previously expanded English source. This is a local source edition, not an upstream signed program update.

## Build and launch

On Windows x64 with .NET Framework 4.8 or newer, extract the entire archive and open PowerShell in the `TFD-offline-main` directory.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Build-English.ps1
```

To compile and run the available isolated desktop screenshot/self-test and updater fixtures:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Build-English.ps1 -Verify
```

Add `-PythonTests` to request the Python regression suite (requires the project runtime dependencies). The script stops on failures and records build evidence in `app\bin\temp\English-verification-*`. It builds the desktop, updater, and publisher and registers the locally built desktop/updater hashes. The original source archive's two executable files are retained unchanged until this build; **do not mistake those original executables for the English build**. After compilation, use:

```powershell
Start-Process .\app\bin\GPW.Client.exe
```

The original package excludes external runtime and game resources. Supply the exact matching external assets listed in `backend/external-assets.json`, including the client name catalog and required runtime, before real runtime checks. Refer to the README for the expected layout. Do not replace a working installation or personal saves blindly; this source is not an official signed release. Official updates may replace local changes or reject modified components. No signing credentials or original signed-release claims were added.

## Translation scope

- C# launcher navigation, dialogs, configuration, save management, setup, updater and publisher strings, errors, status and test label expectations.
- Python application messages, GUI editors, GM tools, diagnostics, runtime messages, comments and fallback labels.
- JavaScript observer messages; English names preferred from the existing client localization provider where available, with existing row identifiers as fallback.
- English README, notices, contributor information, publisher documentation, engineering notes and an English historical changelog summary. The complete original historical changelog is retained separately for fidelity.
- Backend source checksums and corresponding local component identity updated consistently; native and upstream signature validation logic retained.

Chinese author credits, required historical filenames and deliberately non-English test values remain unchanged. Existing user-entered names, save content and unavailable external game assets were not translated. Official terminology from the unavailable client catalog and visual text fit cannot be certified. English in-game localization is outside this source-only scope.

## Verification performed on this source

| Check | Result |
|---|---|
| Repository member integrity | PASS, 397 registered files |
| Python source syntax (AST parse) | PASS, 231 files |
| JavaScript source syntax (`node --check`) | PASS, 60 files |
| C#/Python/JS/CJS Han-character scan | 18 retained source lines, all compatibility paths, credits or Unicode fixtures; see `LOCALIZATION-retained.txt` |
| Full Python regression suite | Incomplete: 90-second timeout; output included successful simulated JS checks, skips and errors |
| Selected legacy import tests | 11 tests executed; failed with 25 error events (including subtests), 4 skipped; Windows-specific `st_file_attributes` is absent on Linux |
| Portability test | 1 skipped; Windows required |
| Windows compilation, desktop render and live runtime | Not executed; Windows .NET Framework toolchain/runtime and external assets unavailable |

This is a source localization, not a certified Windows binary release. The `-Verify` script has not itself been executed on Windows. Successful syntax and integrity checks do not prove runtime compatibility. The full original changelog is retained in `CHANGELOG.upstream.zh.md`.
