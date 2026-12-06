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
if (-not (Test-Path $ExePath)) { throw "missing executable: $ExePath" }

$ver = $Version.TrimStart("v")
$base = if ($env:RUNNER_TEMP) { $env:RUNNER_TEMP } else { [System.IO.Path]::GetTempPath() }
$stage = Join-Path $base "cet-stage"
$outTmp = Join-Path $base "cet-out"
Remove-Item $stage, $outTmp -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path $stage, $outTmp, $OutDir | Out-Null

Copy-Item $ExePath (Join-Path $stage "CET-Glass-Lab.exe") -Force
Copy-Item $IconPath (Join-Path $stage "app.ico") -Force
Copy-Item (Join-Path $PSScriptRoot "install.cmd") $stage -Force
Copy-Item (Join-Path $PSScriptRoot "install.ps1") $stage -Force

$target = Join-Path $outTmp "CETForTheTele-Setup-$ver.exe"
$sed = @"
[Version]
Class=IEXPRESS
SEDVersion=3
[Options]
PackagePurpose=InstallApp
ShowInstallProgramWindow=0
HideExtractAnimation=1
UseLongFileName=1
InsideCompressed=0
CAB_FixedSize=0
CAB_ResvCodeSigning=0
RebootMode=N
InstallPrompt=
DisplayLicense=
FinishMessage=CET Glass Lab (TeleAgent) has been installed. Look for the shortcut on your desktop.
TargetName=$target
FriendlyName=CET Glass Lab (TeleAgent)
AppLaunched=install.cmd
PostInstallCmd=<None>
AdminQuietInstCmd=
UserQuietInstCmd=
SourceFiles=SourceFiles
[Strings]
FILE0="CET-Glass-Lab.exe"
FILE1="install.cmd"
FILE2="install.ps1"
FILE3="app.ico"
[SourceFiles]
SourceFiles0=$stage\
[SourceFiles0]
%FILE0%=
%FILE1%=
%FILE2%=
%FILE3%=
"@
$sedPath = Join-Path $base "cet-setup.sed"
Set-Content -Path $sedPath -Value $sed -Encoding ASCII

& "$env:WINDIR\System32\iexpress.exe" /N /Q $sedPath
if (-not (Test-Path $target)) {
    # Windows PowerShell does not always report an exit code for iexpress;
    # wait briefly and then fail with a clear message instead.
    $deadline = (Get-Date).AddSeconds(180)
    while (-not (Test-Path $target) -and (Get-Date) -lt $deadline) {
        Start-Sleep -Seconds 2
    }
}
if (-not (Test-Path $target)) { throw "iexpress did not produce $target" }

$final = Join-Path $OutDir "CETForTheTele-Setup-$ver.exe"
Move-Item $target $final -Force
$size = [math]::Round((Get-Item $final).Length / 1MB, 1)
Write-Host "installer ready: $final ($size MB)"
