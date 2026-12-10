"""Create the v1.4.5 release and test whether asset upload works from here."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import requests

OWNER, REPO, TAG = "jiahan696", "CETForTheTeleagent", "v1.4.5"
PROXY = "http://127.0.0.1:8899"
NOTES = Path(r"_release_notes_145.md")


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
print("create release:", response.status_code)
if response.status_code == 422:
    release = s.get(f"https://api.github.com/repos/{OWNER}/{REPO}/releases/tags/{TAG}", timeout=30).json()
else:
    release = response.json()
print("release:", release.get("html_url"), "id:", release.get("id"))
if not release.get("id"):
    print(release)
    sys.exit(1)

probe = s.post(
    f"https://uploads.github.com/repos/{OWNER}/{REPO}/releases/{release['id']}/assets",
    params={"name": "probe.txt"},
    data=b"probe",
    headers={"Content-Type": "application/octet-stream"},
    timeout=60,
)
print("upload probe:", probe.status_code, probe.text[:200])
if probe.status_code in (200, 201):
    asset_id = probe.json().get("id")
    if asset_id:
        s.delete(
            f"https://api.github.com/repos/{OWNER}/{REPO}/releases/assets/{asset_id}",
            timeout=30,
        )
    print("UPLOAD_WORKS")
else:
    print("UPLOAD_BROKEN")
