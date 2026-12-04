[CmdletBinding()]
param([switch]$Verify, [switch]$PythonTests)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
Set-Location -LiteralPath $root
$framework = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319'
foreach ($name in @('MSBuild.exe','csc.exe')) {
    if (-not (Test-Path -LiteralPath (Join-Path $framework $name))) { throw "Missing Windows .NET Framework compiler: $name" }
}
$release = Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\NET Framework Setup\NDP\v4\Full' -Name Release
if ($release.Release -lt 528040) { throw '.NET Framework 4.8 or newer is required.' }
$report = Join-Path $root ('app\bin\temp\English-verification-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Force -Path $report | Out-Null
Start-Transcript -LiteralPath (Join-Path $report 'build.log') | Out-Null
try {
    & (Join-Path $root 'app\build.cmd') /t:Build
    if ($LASTEXITCODE -ne 0) { throw "Launcher build failed: $LASTEXITCODE" }
    foreach ($step in @('updater\build.ps1','publisher\build.ps1')) {
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $root $step)
        if ($LASTEXITCODE -ne 0) { throw "Build failed: $step ($LASTEXITCODE)" }
    }
    Copy-Item -LiteralPath (Join-Path $root 'updater\bin\TFD.Updater.exe') -Destination (Join-Path $root 'updater\TFD.Updater.exe') -Force
    $metaPath = Join-Path $root 'member-components.json'
    $meta = Get-Content -LiteralPath $metaPath -Raw | ConvertFrom-Json
    $assemblies = @()
    foreach ($relative in @('app/bin/GPW.Client.exe','updater/TFD.Updater.exe','publisher/bin/TFD.Publish.exe')) {
        $path = Join-Path $root $relative
        $file = Get-Item -LiteralPath $path
        $assembly = [Reflection.AssemblyName]::GetAssemblyName($file.FullName)
        $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
        $assemblies += [ordered]@{path=$relative;bytes=$file.Length;sha256=$hash;assembly=$assembly.FullName}
        if ($relative -eq 'app/bin/GPW.Client.exe') { $meta.desktop.bytes=$file.Length; $meta.desktop.sha256=$hash }
        elseif ($relative -eq 'updater/TFD.Updater.exe') { $meta.updater.bytes=$file.Length; $meta.updater.sha256=$hash }
    }
    $meta | Add-Member -NotePropertyName localBuildStatus -NotePropertyValue 'Locally rebuilt English binaries; not an upstream signed release' -Force
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    [IO.File]::WriteAllText($metaPath, ($meta | ConvertTo-Json -Depth 30), $utf8)
    [IO.File]::WriteAllText((Join-Path $report 'assemblies.json'), ($assemblies | ConvertTo-Json -Depth 6), $utf8)
    Write-Host 'All three programs compiled successfully.' -ForegroundColor Green
    if ($Verify) {
        $launcher = Join-Path $root 'app\bin\GPW.Client.exe'
        foreach ($check in @(@{Arg='--desktop-self-test';File='desktop.json'},@{Arg='--screenshot';File='launcher.png'})) {
            $output = Join-Path $report $check.File
            $process = Start-Process -FilePath $launcher -ArgumentList @($check.Arg, ('"' + $output + '"')) -PassThru -Wait
            if ($process.ExitCode -ne 0 -or -not (Test-Path -LiteralPath $output)) { throw "Desktop check failed: $($check.Arg) ($($process.ExitCode)). See $report" }
        }
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $root 'updater\test.ps1')
        if ($LASTEXITCODE -ne 0) { throw "Updater fixtures failed: $LASTEXITCODE" }
        Write-Host 'Desktop and updater checks passed.' -ForegroundColor Green
    }
    if ($PythonTests) {
        & python -B -X utf8 -m unittest discover -s tests -v
        if ($LASTEXITCODE -ne 0) { throw "Python tests failed: $LASTEXITCODE" }
    }
    Write-Host "Build evidence: $report"
} finally { Stop-Transcript | Out-Null }
