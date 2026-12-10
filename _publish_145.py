"""Create the v1.4.5 release and upload the installer, tunnel in-process."""
from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent / "_tools"))
from gh_proxy import Server, Tunnel  # noqa: E402

OWNER, REPO, TAG = "jiahan696", "CETForTheTeleagent", "v1.4.5"
ASSET = Path("installer/out/CETForTheTele-Setup-1.4.5.exe")
NOTES = Path("_release_notes_145.md")
PROXY = "http://127.0.0.1:8899"
STARTED = time.time()


def log(message: str) -> None:
    print(f"[{time.time()-STARTED:6.1f}s] {message}", flush=True)


def token() -> str:
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    out = subprocess.run(
        ["git", "credential", "fill"],
        input=b"protocol=https\nhost=github.com\n\n",
        capture_output=True,
        env=env,
    )
    for line in out.stdout.decode("utf-8", "replace").splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    raise SystemExit("no token")


server = Server(("127.0.0.1", 8899), Tunnel)
threading.Thread(target=server.serve_forever, daemon=True).start()
time.sleep(0.5)
log("tunnel up")

s = requests.Session()
s.proxies = {"http": PROXY, "https": PROXY}
s.headers.update(
    {
        "Authorization": f"Bearer {token()}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "cet-release",
    }
)

body = NOTES.read_text(encoding="utf-8")
log("creating release")
response = s.post(
    f"https://api.github.com/repos/{OWNER}/{REPO}/releases",
    json={
        "tag_name": TAG,
        "name": "CET Glass Lab · TeleAgent 版 v1.4.5",
        "body": body,
        "draft": False,
        "prerelease": False,
        "target_commitish": "main",
    },
    timeout=60,
)
if response.status_code == 422:
    release = s.get(f"https://api.github.com/repos/{OWNER}/{REPO}/releases/tags/{TAG}", timeout=30).json()
    log(f"release already exists: {release.get('html_url')}")
elif response.status_code in (200, 201):
    release = response.json()
    log(f"release created: {release['html_url']}")
else:
    log(f"create failed: {response.status_code} {response.text[:200]}")
    sys.exit(1)

release_id = release["id"]
existing = {a["name"] for a in release.get("assets", [])}
if ASSET.name in existing:
    log("asset already uploaded")
else:
    size = ASSET.stat().st_size
    log(f"uploading {ASSET.name} ({size/1048576:.1f} MB)")
    with open(ASSET, "rb") as handle:
        upload = s.post(
            f"https://uploads.github.com/repos/{OWNER}/{REPO}/releases/{release_id}/assets",
            params={"name": ASSET.name},
            data=handle,
            headers={"Content-Type": "application/octet-stream"},
            timeout=(30, 1800),
        )
    if upload.status_code not in (200, 201):
        log(f"upload failed: {upload.status_code} {upload.text[:300]}")
        sys.exit(1)
    asset = upload.json()
    log(f"uploaded: {asset['browser_download_url']} size={asset['size']}")

final = s.get(f"https://api.github.com/repos/{OWNER}/{REPO}/releases/tags/{TAG}", timeout=30).json()
log(f"release: {final['html_url']}")
for asset in final.get("assets", []):
    log(f"  asset {asset['name']} {asset['size']/1048576:.1f} MB digest={asset.get('digest')}")
    if asset["name"] == ASSET.name:
        local = hashlib.sha256(ASSET.read_bytes()).hexdigest()
        log(f"  local sha256={local}")
server.shutdown()
