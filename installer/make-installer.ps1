param(
    [string]$Version = "v1.1.0",
    [string]$ExePath = "",
    [string]$IconPath = "",
    [string]$OutDir = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
if (-not $ExePath) { $ExePath = Join-Path $root "dist\CET-Glass-Lab.exe" }
if (-not $IconPath) { $IconPath = Join-Path $root "assets\app.ico" }
if (-not $OutDir) { $OutDir = Join-Path $PSScriptRoot "out" }
$OutDir = [System.IO.Path]::GetFullPath($OutDir)
if (-not (Test-Path $ExePath)) { throw "missing executable: $ExePath" }
if (-not (Test-Path $IconPath)) { throw "missing icon: $IconPath" }
$modelDir = Join-Path (Split-Path -Parent $ExePath) "models"
if (-not (Test-Path $modelDir)) {
    throw "missing bundled ASR model: $modelDir (run build.ps1, it copies models\ into dist\)"
}

$ver = $Version.TrimStart("v")
$iss = Join-Path $PSScriptRoot "CETForTheTele.iss"

$candidates = @(
    "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
    "$env:ProgramFiles\Inno Setup 6\ISCC.exe",
    "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
)
$iscc = $candidates | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $iscc) { throw "ISCC.exe (Inno Setup 6) not found. Install it: winget install JRSoftware.InnoSetup" }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

& $iscc /Qp `
    "/DAppVersion=$ver" `
    "/DSourceDir=$(Split-Path -Parent $ExePath)" `
    "/DIconFile=$IconPath" `
    "/DOutputDir=$OutDir" `
    $iss
if ($LASTEXITCODE -ne 0) { throw "ISCC failed with exit code $LASTEXITCODE" }

$final = Join-Path $OutDir "CETForTheTele-Setup-$ver.exe"
if (-not (Test-Path $final)) { throw "installer not produced: $final" }
$size = [math]::Round((Get-Item $final).Length / 1MB, 1)
Write-Host "installer ready: $final ($size MB)"

