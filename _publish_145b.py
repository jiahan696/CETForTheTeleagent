"""Publish v1.4.5 with retries - this network drops TLS handshakes often."""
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
START = time.time()


def log(msg: str) -> None:
    print(f"[{time.time()-START:6.1f}s] {msg}", flush=True)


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


def new_session() -> requests.Session:
    session = requests.Session()
    session.proxies = {"http": PROXY, "https": PROXY}
    session.headers.update(
        {
            "Authorization": f"Bearer {token()}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "cet-release",
        }
    )
    return session


def release_exists(session: requests.Session) -> dict | None:
    response = session.get(
        f"https://api.github.com/repos/{OWNER}/{REPO}/releases/tags/{TAG}", timeout=(20, 60)
    )
    return response.json() if response.status_code == 200 else None


def ensure_release() -> dict:
    body = NOTES.read_text(encoding="utf-8")
    last = None
    for attempt in range(8):
        try:
            session = new_session()
            existing = release_exists(session)
            if existing:
                log(f"release exists: {existing['html_url']}")
                return existing
            response = session.post(
                f"https://api.github.com/repos/{OWNER}/{REPO}/releases",
                json={
                    "tag_name": TAG,
                    "name": "CET Glass Lab · TeleAgent 版 v1.4.5",
                    "body": body,
                    "draft": False,
                    "prerelease": False,
                    "target_commitish": "main",
                },
                timeout=(20, 90),
            )
            if response.status_code in (200, 201):
                log(f"release created: {response.json()['html_url']}")
                return response.json()
            if response.status_code == 422:
                existing = release_exists(session)
                if existing:
                    return existing
            last = f"{response.status_code} {response.text[:120]}"
        except Exception as exc:
            last = f"{type(exc).__name__}: {exc}"
        log(f"  attempt {attempt+1} failed ({last}); retry")
        time.sleep(3)
    raise SystemExit(f"could not create release: {last}")


def upload(release: dict) -> dict:
    size = ASSET.stat().st_size
    existing = {a["name"]: a for a in release.get("assets", [])}
    if ASSET.name in existing:
        log("asset already present")
        return existing[ASSET.name]
    for attempt in range(6):
        try:
            session = new_session()
            log(f"uploading {size/1048576:.1f} MB (attempt {attempt+1})")
            with open(ASSET, "rb") as handle:
                response = session.post(
                    f"https://uploads.github.com/repos/{OWNER}/{REPO}/releases/{release['id']}/assets",
                    params={"name": ASSET.name},
                    data=handle,
                    headers={"Content-Type": "application/octet-stream"},
                    timeout=(30, 1800),
                )
            if response.status_code in (200, 201):
                asset = response.json()
                log(f"uploaded: {asset['browser_download_url']} size={asset['size']}")
                return asset
            log(f"  upload failed {response.status_code}: {response.text[:150]}")
            if response.status_code == 422:
                current = release_exists(session)
                if current:
                    for item in current.get("assets", []):
                        if item["name"] == ASSET.name:
                            return item
        except Exception as exc:
            log(f"  upload error: {type(exc).__name__}: {exc}")
        time.sleep(4)
    raise SystemExit("upload failed after retries")


release = ensure_release()
asset = upload(release)
local_sha = hashlib.sha256(ASSET.read_bytes()).hexdigest()
log(f"local sha256: {local_sha}")
log(f"remote digest: {asset.get('digest')}  state={asset.get('state')}")
log(f"release: https://github.com/{OWNER}/{REPO}/releases/tag/{TAG}")
server.shutdown()
