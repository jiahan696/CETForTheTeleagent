param([Parameter(Mandatory = $true)][string]$Dest)

$ErrorActionPreference = "Stop"
$exe = Join-Path $Dest "CET-Glass-Lab.exe"
$icon = Join-Path $Dest "app.ico"
$appName = "CET Glass Lab (TeleAgent)"

# --- shortcuts -------------------------------------------------------------
$shell = New-Object -ComObject WScript.Shell
$startDir = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs\CET Glass Lab"
New-Item -ItemType Directory -Force -Path $startDir | Out-Null
$targets = @((Join-Path $startDir "$appName.lnk"))
$desktop = [Environment]::GetFolderPath("Desktop")
if ($desktop) { $targets += (Join-Path $desktop "$appName.lnk") }
foreach ($link in $targets) {
    $shortcut = $shell.CreateShortcut($link)
    $shortcut.TargetPath = $exe
    $shortcut.WorkingDirectory = $Dest
    if (Test-Path $icon) { $shortcut.IconLocation = "$icon,0" }
    $shortcut.Description = "CET Glass Lab - mock exams and listening drill (TeleAgent edition)"
    $shortcut.Save()
}

# --- uninstaller -----------------------------------------------------------
$uninstall = Join-Path $Dest "uninstall.ps1"
@'
$ErrorActionPreference = "SilentlyContinue"
$Dest = Split-Path -Parent $MyInvocation.MyCommand.Path
$appName = "CET Glass Lab (TeleAgent)"
Remove-Item (Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs\CET Glass Lab") -Recurse -Force
Remove-Item (Join-Path ([Environment]::GetFolderPath("Desktop")) "$appName.lnk") -Force
Remove-Item "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\CETForTheTele" -Recurse -Force
Get-Process -Name "CET-Glass-Lab" | Where-Object { $_.Path -like "$Dest*" } | Stop-Process -Force
Start-Process -WindowStyle Hidden -FilePath "cmd.exe" -ArgumentList "/c timeout /t 2 >nul & rmdir /s /q `"$Dest`""
'@ | Set-Content -Path $uninstall -Encoding UTF8

# --- "apps and features" entry --------------------------------------------
$key = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\CETForTheTele"
New-Item -Path $key -Force | Out-Null
Set-ItemProperty -Path $key -Name "DisplayName" -Value $appName
Set-ItemProperty -Path $key -Name "DisplayVersion" -Value "1.1.0"
Set-ItemProperty -Path $key -Name "Publisher" -Value "CET Glass Lab"
Set-ItemProperty -Path $key -Name "InstallLocation" -Value $Dest
if (Test-Path $icon) { Set-ItemProperty -Path $key -Name "DisplayIcon" -Value "$icon,0" }
Set-ItemProperty -Path $key -Name "UninstallString" -Value "powershell -NoProfile -ExecutionPolicy Bypass -File `"$uninstall`""
Set-ItemProperty -Path $key -Name "NoModify" -Value 1 -Type DWord
Set-ItemProperty -Path $key -Name "NoRepair" -Value 1 -Type DWord

Write-Host "Installed to $Dest"
