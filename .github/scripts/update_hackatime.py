"""Update the Hackatime section in README.md using Python stdlib only."""

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ENDPOINT = "https://hackatime.hackclub.com/api/hackatime/v1/users/current/stats/last_7_days"
README_PATH = Path(__file__).resolve().parents[2] / "README.md"
START = "<!--START_SECTION:waka-->"
END = "<!--END_SECTION:waka-->"
MAX_LANGS = 5
BAR_WIDTH = 20


def format_duration(seconds: float) -> str:
    mins = int(round(seconds / 60))
    hrs, mins = divmod(mins, 60)
    if hrs and mins:
        return f"{hrs} hr {mins} mins"
    if hrs:
        return f"{hrs} hr"
    return f"{mins} mins"


def make_bar(percent: float) -> str:
    filled = max(0, min(BAR_WIDTH, int(round(percent / 100.0 * BAR_WIDTH))))
    return "█" * filled + "░" * (BAR_WIDTH - filled)


def fetch_stats(api_key: str) -> dict:
    attempts = [
        ("Bearer", ENDPOINT, {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}),
        ("Query", f"{ENDPOINT}?{urllib.parse.urlencode({'api_key': api_key})}", {"Accept": "application/json"}),
    ]
    last_err = None
    for label, url, headers in attempts:
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                print(f"Auth mode {label}: HTTP {resp.status}")
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            print(f"Auth mode {label}: HTTP {e.code}")
            last_err = f"{label} HTTP {e.code}"
        except urllib.error.URLError as e:
            print(f"Auth mode {label}: URLError {e.reason}")
            last_err = f"{label} {e.reason}"
    raise RuntimeError(f"Failed to fetch Hackatime stats ({last_err})")


def render_block(payload: dict) -> str:
    data = payload.get("data") or {}
    languages = [
        l for l in (data.get("languages") or [])
        if (l.get("total_seconds") or 0) > 0
    ][:MAX_LANGS]
    total_text = data.get("human_readable_total_including_other_language") or data.get("human_readable_total") or ""
    if not languages:
        return ""
    lines = ["```text"]
    if total_text:
        lines.append(f"Last 7 days: {total_text}")
        lines.append("")
    for lang in languages:
        name = str(lang.get("name", "Unknown"))[:16].ljust(16)
        dur = (lang.get("text") or format_duration(float(lang.get("total_seconds", 0))))[:14].ljust(14)
        pct = float(lang.get("percent", 0.0))
        lines.append(f"{name} {dur} {make_bar(pct)} {pct:5.1f}%")
    lines.append("```")
    return "\n".join(lines)


def main() -> int:
    api_key = os.environ.get("WAKATIME_API_KEY", "").strip()
    if not api_key:
        print("WAKATIME_API_KEY secret is empty.", file=sys.stderr)
        return 1

    payload = fetch_stats(api_key)
    block = render_block(payload)
    if not block:
        print("No coding activity yet in last_7_days; leaving README unchanged.")
        return 0

    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(rf"({re.escape(START)})(.*?)({re.escape(END)})", re.DOTALL)
    if not pattern.search(readme):
        print("Marker tags not found in README.md.", file=sys.stderr)
        return 1

    updated = pattern.sub(rf"\1\n{block}\n\3", readme, count=1)
    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print("README.md updated with latest Hackatime stats.")
    else:
        print("README.md already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
