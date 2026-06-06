#!/usr/bin/env python3
"""token-saver — session-based weekly report.

Emits RTK and Headroom **weekly** saved-token totals (separately) ONCE per ISO
week, on the first run that happens on a Monday (local time). State is kept in
~/.token-saver/weekly_state.json so it fires only once per week.

Designed to be called at the START of every token-saver invocation:
    python scripts/weekly_report.py
- Prints a markdown block ONLY when a report is due (otherwise prints nothing),
  so the agent can simply include stdout when it is non-empty.
- No OS scheduler / cron needed — portable across Claude, Codex, Antigravity, hermes.

Flags:
    --check   Print JSON status ({due, today, is_monday, iso_week, last_report_week}) and exit.
    --force   Emit the report now regardless of weekday / last-run (does not require Monday).
    --no-state  Do not write state (useful with --force for ad-hoc checks).
"""
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta

# Windows consoles default to cp949 (Korean) and choke on emoji — force UTF-8.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

STATE_DIR = os.path.join(os.path.expanduser("~"), ".token-saver")
STATE_FILE = os.path.join(STATE_DIR, "weekly_state.json")


def _run(cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (p.stdout or "").strip()
    except Exception:
        return ""


def iso_week_key(d):
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def load_state():
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(state):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def pick_week(weeks, target):
    """Return the weekly bucket containing `target` date, else the latest bucket."""
    for w in weeks:
        try:
            ws = date.fromisoformat(w["week_start"])
            we = date.fromisoformat(w["week_end"])
            if ws <= target <= we:
                return w
        except Exception:
            continue
    return weeks[-1] if weeks else None


def rtk_week(target):
    if not shutil.which("rtk"):
        return None
    raw = _run(["rtk", "gain", "--weekly", "--format", "json"])
    try:
        data = json.loads(raw)
    except Exception:
        return None
    return pick_week(data.get("weekly", []), target)


def headroom_week():
    """Best-effort parse of `headroom perf --hours 168` for saved tokens."""
    if not shutil.which("headroom"):
        return None
    raw = _run(["headroom", "perf", "--hours", "168"])
    if not raw or "No performance data" in raw:
        return None
    saved = None
    m = re.search(r"(?:tokens?\s*saved|saved)[^\d]{0,24}([\d,]+)", raw, re.I)
    if m:
        try:
            saved = int(m.group(1).replace(",", ""))
        except Exception:
            saved = None
    pct = None
    m2 = re.search(r"([\d.]+)\s*%", raw)
    if m2:
        try:
            pct = float(m2.group(1))
        except Exception:
            pct = None
    return {"saved": saved, "pct": pct}


def build_report(iso_week, target):
    r = rtk_week(target)
    h = headroom_week()
    lines = [f"📅 **주간 토큰 절약 리포트 — {iso_week}** (매주 월요일 / 지난 한 주 누적)"]
    if r:
        lines.append(
            f"- **RTK**: {r.get('week_start', '?')}~{r.get('week_end', '?')} · "
            f"saved ≈ {int(r.get('saved_tokens', 0)):,} tok "
            f"({float(r.get('savings_pct', 0)):.1f}%) · cmds={r.get('commands', 0)} · via `rtk gain --weekly`"
        )
    else:
        lines.append("- **RTK**: used=no (데이터 없음) — 활성: `rtk init -g --codex|--agent hermes`")
    if h and h.get("saved") is not None:
        pct = f" ({h['pct']:.1f}%)" if h.get("pct") is not None else ""
        lines.append(f"- **Headroom**: saved ≈ {h['saved']:,} tok{pct} · via `headroom perf --hours 168`")
    elif h is not None:
        lines.append("- **Headroom**: 데이터 있음(수치 파싱 실패) — `headroom perf --hours 168` 참조")
    else:
        lines.append("- **Headroom**: used=no (proxy 미라우팅) — 활성: `headroom proxy` + base URL 라우팅")
    return "\n".join(lines)


def main():
    args = set(sys.argv[1:])
    today = date.today()
    iso_week = iso_week_key(today)
    is_monday = today.weekday() == 0
    state = load_state()
    last = state.get("last_report_week")
    due = ("--force" in args) or (is_monday and last != iso_week)

    if "--check" in args:
        print(json.dumps({
            "due": due, "today": today.isoformat(), "is_monday": is_monday,
            "iso_week": iso_week, "last_report_week": last,
        }, ensure_ascii=False))
        return

    if not due:
        return  # silent: nothing to emit this run

    # Report the week that just ended (yesterday's week on Monday).
    target = today - timedelta(days=1)
    print(build_report(iso_week, target))

    if "--no-state" not in args:
        state["last_report_week"] = iso_week
        state["last_report_at"] = datetime.now().isoformat(timespec="seconds")
        save_state(state)


if __name__ == "__main__":
    main()
