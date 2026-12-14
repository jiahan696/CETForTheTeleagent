"""Wait for the installer workflow and report the attached asset."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time

OWNER, REPO, TAG = "jiahan696", "CETForTheTeleagent", "v1.4.9"
IPS = ["140.82.112.6", "140.82.113.6", "20.205.243.168"]

env = dict(os.environ)
env["GIT_TERMINAL_PROMPT"] = "0"
out = subprocess.run(
    ["git", "credential", "fill"], input=b"protocol=https\nhost=github.com\n\n",
    capture_output=True, env=env,
)
TOKEN = ""
for line in out.stdout.decode("utf-8", "replace").splitlines():
    if line.startswith("password="):
        TOKEN = line.split("=", 1)[1]


def api(method: str, path: str, payload=None, ip_list=None):
    for ip in (ip_list or IPS):
        args = [
            "curl", "-s", "-w", "\n%{http_code}", "-X", method, "--max-time", "30",
            "--resolve", f"api.github.com:443:{ip}",
            "-H", f"Authorization: Bearer {TOKEN}",
            "-H", "Accept: application/vnd.github+json",
            "-H", "X-GitHub-Api-Version: 2022-11-28",
            "-H", "User-Agent: cet-release",
            f"https://api.github.com{path}",
        ]
        if payload is not None:
            args += ["-H", "Content-Type: application/json", "-d", json.dumps(payload)]
        res = subprocess.run(args, capture_output=True).stdout.decode("utf-8", "replace")
        body, _, code = res.rpartition("\n")
        if code.strip() in ("200", "201", "204", "404", "422"):
            return int(code), body
    return 0, ""


deadline = time.time() + 20 * 60
last = ""
while time.time() < deadline:
    code, body = api("GET", f"/repos/{OWNER}/{REPO}/actions/runs?per_page=5")
    runs = json.loads(body).get("workflow_runs", []) if body else []
    run = next((r for r in runs if r.get("name") == "Release installer"), None)
    if run:
        state = f"{run['status']}/{run.get('conclusion')}"
        if state != last:
            print(f"run {run['id']}: {state}", flush=True)
            last = state
        if run["status"] == "completed":
            print("log:", run["html_url"], flush=True)
            break
    time.sleep(15)

code, body = api("GET", f"/repos/{OWNER}/{REPO}/releases/tags/{TAG}")
release = json.loads(body) if body else {}
print("release:", release.get("html_url"))
for asset in release.get("assets", []):
    print(f"asset {asset['name']} {asset['size']/1048576:.1f} MB state={asset['state']}")
