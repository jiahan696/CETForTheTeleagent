; Inno Setup script for the CET Glass Lab (TeleAgent) installer.
; Build: ISCC.exe /DAppVersion=1.1.0 CETForTheTele.iss
; The wizard lets the user pick the destination directory.

#define AppName "CET Glass Lab (TeleAgent)"

#ifndef AppVersion
  #define AppVersion "1.1.0"
#endif
#ifndef SourceDir
  #define SourceDir "..\dist"
#endif
#ifndef IconFile
  #define IconFile "..\assets\app.ico"
#endif
#ifndef OutputDir
  #define OutputDir "out"
#endif

[Setup]
AppId={{8145DDF8-7C3C-48AB-B891-13232D24CC0C}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher=CET Glass Lab
AppPublisherURL=https://github.com/jiahan696/CETForTheTeleagent
AppSupportURL=https://github.com/jiahan696/CETForTheTeleagent/issues
AppUpdatesURL=https://github.com/jiahan696/CETForTheTeleagent/releases
DefaultDirName={localappdata}\Programs\CETForTheTele
DefaultGroupName=CET Glass Lab
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir={#OutputDir}
OutputBaseFilename=CETForTheTele-Setup-{#AppVersion}
SetupIconFile={#IconFile}
UninstallDisplayIcon={app}\app.ico
Compression=lzma2/normal
SolidCompression=yes
WizardStyle=modern
WizardSizePercent=110
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
AllowNoIcons=yes

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: checkedonce

[Files]
Source: "{#SourceDir}\CET-Glass-Lab.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#IconFile}"; DestDir: "{app}"; DestName: "app.ico"; Flags: ignoreversion
Source: "{#SourceDir}\models\*"; DestDir: "{app}\models"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\CET Glass Lab"; Filename: "{app}\CET-Glass-Lab.exe"; IconFilename: "{app}\app.ico"; Comment: "CET mock exams and listening drill"
Name: "{autodesktop}\CET Glass Lab"; Filename: "{app}\CET-Glass-Lab.exe"; IconFilename: "{app}\app.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\CET-Glass-Lab.exe"; Description: "{cm:LaunchProgram,CET Glass Lab}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}"


