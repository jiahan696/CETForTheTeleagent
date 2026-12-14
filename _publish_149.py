"""Create release v1.4.9 and dispatch the installer workflow (API via pinned IP)."""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

OWNER, REPO, TAG = "jiahan696", "CETForTheTeleagent", "v1.4.9"
IPS = ["140.82.112.6", "140.82.113.6", "20.205.243.168"]


def token() -> str:
    env = dict(os.environ) if (os := __import__("os")) else {}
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


TOKEN = token()


def api(method: str, path: str, payload: dict | None = None) -> tuple[int, str]:
    for ip in IPS:
        args = [
            "curl",
            "-s",
            "-w",
            "\n%{http_code}",
            "-X",
            method,
            "--max-time",
            "40",
            "--resolve",
            f"api.github.com:443:{ip}",
            "-H",
            f"Authorization: Bearer {TOKEN}",
            "-H",
            "Accept: application/vnd.github+json",
            "-H",
            "X-GitHub-Api-Version: 2022-11-28",
            "-H",
            "User-Agent: cet-release",
            f"https://api.github.com{path}",
        ]
        if payload is not None:
            args += ["-H", "Content-Type: application/json", "-d", json.dumps(payload)]
        out = subprocess.run(args, capture_output=True).stdout.decode("utf-8", "replace")
        body, _, code = out.rpartition("\n")
        if code.strip() in ("200", "201", "204", "422"):
            return int(code), body
        print(f"  {ip} -> {code.strip()}", flush=True)
    return 0, ""


notes = Path("_release_notes_149.md")
code, body = api("POST", f"/repos/{OWNER}/{REPO}/releases", {
    "tag_name": TAG,
    "name": "CET Glass Lab · v1.4.9",
    "body": notes.read_text(encoding="utf-8") if notes.exists() else "",
    "draft": False,
    "prerelease": False,
    "target_commitish": "main",
})
print("create release:", code)
release = json.loads(body) if body else {}
if code == 422:
    code, body = api("GET", f"/repos/{OWNER}/{REPO}/releases/tags/{TAG}")
    release = json.loads(body)
print("release:", release.get("html_url"))

code, body = api("POST", f"/repos/{OWNER}/{REPO}/actions/workflows/release.yml/dispatches", {
    "ref": "main",
    "inputs": {"tag": TAG},
})
print("dispatch:", code, body[:120])

time.sleep(8)
code, body = api("GET", f"/repos/{OWNER}/{REPO}/actions/runs?per_page=3")
runs = json.loads(body).get("workflow_runs", []) if body else []
for run in runs[:3]:
    print(f"run {run['id']} {run['status']}/{run.get('conclusion')} {run['html_url']}")
