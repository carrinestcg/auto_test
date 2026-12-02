#!/usr/bin/env python3
"""平日撈 carrine.s 身上未 Closed 的 Jira / QA Task，寫檔並跳出通知。

含 Scheduled（即使 Resolution 已是 Resolved）。Flask 工作台共用 fetch_open_issues()。
"""
from __future__ import annotations

import json
import os
import ssl
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

APP_DIR = Path(__file__).resolve().parent
OUT_PATH = Path("/Users/carrine/Documents/qa-agent/docs/jira-notes/carrine-open-issues.md")
TZ = ZoneInfo("Asia/Taipei")
JIRA_USER = "carrine.s"
JIRA_BASE_DEFAULT = "https://jira.tc-gaming.co/jira"


def _load_dotenv() -> None:
    for path in (APP_DIR / ".env",):
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def _ssl_context():
    # 與 create_qa_task / calculate_workdays 相同：內網 Jira 預設不驗憑證
    verify = os.environ.get("JIRA_SSL_VERIFY", "false").lower() not in ("0", "false", "no")
    return None if verify else ssl._create_unverified_context()


def _jira_post(path: str, body: dict) -> dict:
    base = os.environ.get("JIRA_BASE_URL", JIRA_BASE_DEFAULT).rstrip("/")
    token = os.environ.get("JIRA_TOKEN") or os.environ.get("JIRA_BEARER_TOKEN")
    if not token:
        raise RuntimeError("找不到 JIRA_TOKEN（請放在 qa-agent/.env 或 auto_test/.env）")
    data = json.dumps(body).encode()
    req = urllib.request.Request(
        f"{base}{path}",
        data=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, context=_ssl_context(), timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode(errors="replace")[:500]
        raise RuntimeError(f"Jira {exc.code}：{detail or exc.reason}") from exc


def _search(jql: str, limit: int = 80) -> tuple[int, list]:
    res = _jira_post(
        "/rest/api/2/search",
        {
            "jql": jql,
            "maxResults": limit,
            "fields": [
                "summary",
                "status",
                "issuetype",
                "updated",
                "fixVersions",
                "parent",
            ],
        },
    )
    return int(res.get("total") or 0), res.get("issues") or []


def _browse(key: str) -> str:
    base = os.environ.get("JIRA_BASE_URL", JIRA_BASE_DEFAULT).rstrip("/")
    return f"{base}/browse/{key}"


def _row(issue: dict) -> dict:
    fields = issue.get("fields") or {}
    parent = (fields.get("parent") or {}).get("key") or "-"
    versions = ", ".join(
        v.get("name") or "" for v in (fields.get("fixVersions") or [])[:2]
    )
    return {
        "key": issue.get("key") or "",
        "type": (fields.get("issuetype") or {}).get("name") or "",
        "status": (fields.get("status") or {}).get("name") or "",
        "parent": parent,
        "summary": fields.get("summary") or "",
        "fix": versions,
        "url": _browse(issue.get("key") or ""),
    }


def _md_table(headers: list[str], rows: list[list[str]]) -> str:
    line = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(cells) + " |" for cells in rows]
    return "\n".join([line, sep, *body]) if rows else line + "\n" + sep + "\n| （無） |"


def _notify(title: str, body: str) -> None:
    script = (
        f'display notification {json.dumps(body, ensure_ascii=False)} '
        f'with title {json.dumps(title, ensure_ascii=False)}'
    )
    subprocess.run(["osascript", "-e", script], check=False)


def _open_report() -> None:
    subprocess.run(["open", str(OUT_PATH)], check=False)


# 只依 status 名稱排除已關單。不要用 resolution is EMPTY：
# Scheduled 常仍帶 Resolution=Resolved，會被漏掉（例 TCG-168428）。
# JQL 不可寫 Verified：此 Jira 沒有這個 status 值，會 HTTP 400。
_CLOSED_STATUSES = {"closed", "cancelled", "canceled", "done"}


def _is_closed(status: str) -> bool:
    return str(status or "").strip().lower() in _CLOSED_STATUSES


def fetch_open_issues(user: str = JIRA_USER, limit: int = 200) -> dict:
    """撈指派給 user、status 不是 Closed 的單（含 Scheduled）。"""
    user = (user or JIRA_USER).strip()
    total, issues = _search(
        f'assignee = "{user}" AND status != Closed ORDER BY updated DESC',
        limit,
    )
    rows = [_row(i) for i in issues]
    qa_open = [
        r for r in rows
        if r["type"] == "QA Task" and not _is_closed(r["status"])
    ]
    others = [
        r for r in rows
        if r["type"] != "QA Task" and not _is_closed(r["status"])
    ]
    return {
        "user": user,
        "total": total,
        "qa_open": qa_open,
        "others": others,
    }


def build_report(now: datetime) -> tuple[str, str]:
    user = JIRA_USER
    data = fetch_open_issues(user)
    qa_open = data["qa_open"]
    others = data["others"]

    qa_lines = [
        [
            f"[{r['key']}]({r['url']})",
            r["parent"],
            r["summary"],
            r["fix"] or "-",
        ]
        for r in qa_open
    ]
    other_lines = [
        [
            f"[{r['key']}]({r['url']})",
            r["type"],
            r["status"],
            r["summary"],
        ]
        for r in others
    ]
    md = "\n".join(
        [
            f"# {user} 未結案清單",
            "",
            f"更新時間：{now.strftime('%Y-%m-%d %H:%M')}（台北）",
            f"QA Task（未 Closed）：**{len(qa_open)}** 張；其他未 Closed：**{len(others)}** 張。",
            "",
            "## QA Task（未 Closed）",
            "",
            _md_table(["單號", "主單", "標題", "Fix Version"], qa_lines),
            "",
            "## 其他未 Closed（CR / Bug / Production Issue）",
            "",
            _md_table(["單號", "類型", "狀態", "標題"], other_lines),
            "",
        ]
    )
    notify = (
        f"QA Task（未 Closed）{len(qa_open)} 張，其他未 Closed {len(others)} 張"
    )
    return md, notify


def main() -> int:
    now = datetime.now(TZ)
    if "--now" not in sys.argv and now.weekday() >= 5:
        return 0
    _load_dotenv()
    try:
        md, notify = build_report(now)
    except Exception as exc:
        OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUT_PATH.write_text(
            f"# 撈單失敗\n\n{now.strftime('%Y-%m-%d %H:%M')}\n\n{exc}\n",
            encoding="utf-8",
        )
        _notify("Jira 未結案提醒失敗", str(exc)[:180])
        _open_report()
        print(exc, file=sys.stderr)
        return 1
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(md, encoding="utf-8")
    _notify("Jira 未結案提醒", notify)
    _open_report()
    print(notify)
    print(OUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
