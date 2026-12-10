"""Bundle the ASR model in the installer and bump to 1.4.6."""
from pathlib import Path

iss = Path("installer/CETForTheTele.iss")
t = iss.read_text(encoding="utf-8")
if "models" not in t:
    t = t.replace(
        '''Source: "{#IconFile}"; DestDir: "{app}"; DestName: "app.ico"; Flags: ignoreversion''',
        '''Source: "{#IconFile}"; DestDir: "{app}"; DestName: "app.ico"; Flags: ignoreversion
Source: "{#SourceDir}\\models\\*"; DestDir: "{app}\\models"; Flags: ignoreversion recursesubdirs createallsubdirs''',
    )
    iss.write_text(t, encoding="utf-8")
print("iss models:", "{#SourceDir}\\models\\*" in t)

mk = Path("installer/make-installer.ps1")
m = mk.read_text(encoding="utf-8")
if "models" not in m:
    m = m.replace(
        '''if (-not (Test-Path $IconPath)) { throw "missing icon: $IconPath" }''',
        '''if (-not (Test-Path $IconPath)) { throw "missing icon: $IconPath" }
$modelDir = Join-Path (Split-Path -Parent $ExePath) "models"
if (-not (Test-Path $modelDir)) {
    throw "missing bundled ASR model: $modelDir (run build.ps1, it copies models\\ into dist\\)"
}''',
    )
    mk.write_text(m, encoding="utf-8")
print("script check:", "missing bundled ASR model" in m)

for path, old, new in (
    (Path("build.ps1"), "1.4.5", "1.4.6"),
    (Path("pyproject.toml"), 'version = "1.4.5"', 'version = "1.4.6"'),
):
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace(old, new), encoding="utf-8")
print("version:", "1.4.6" in Path("build.ps1").read_text(encoding="utf-8"))
