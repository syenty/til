#!/usr/bin/env python3
"""TIL 노트를 읽어 카드형 HTML 페이지(site/index.html)를 만든다.

사용법: python3 scripts/build_site.py
- 날짜: 노트에 `> 날짜: YYYY-MM-DD`가 있으면 그것, 없으면 git에 처음 추가된 날(KST),
  아직 커밋 전이면 오늘(KST).
- 요약: `> 한 줄 요약:` 줄 (없으면 첫 인용문/문단)
- 핵심: `## 핵심 내용` (없으면 첫 `##` 섹션)의 글머리표, `## 왜 중요한가`의 글머리표
- 출처: `## 출처` 섹션의 링크 (없으면 본문의 외부 링크)
"""
import html
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/syenty/til/blob/master/"
KST = timezone(timedelta(hours=9))
SKIP_DIRS = {"site", "scripts", ".git", ".github"}

LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def inline(md: str) -> str:
    """제한된 인라인 마크다운(**굵게**, `코드`, [링크](url))을 안전한 HTML로."""
    out, pos = [], 0
    for m in LINK.finditer(md):
        out.append(_fmt(md[pos:m.start()]))
        url = m.group(2)
        if url.startswith(("http://", "https://")):
            out.append('<a href="%s">%s</a>' % (html.escape(url, quote=True), _fmt(m.group(1))))
        else:
            out.append(_fmt(m.group(1)))
        pos = m.end()
    out.append(_fmt(md[pos:]))
    return "".join(out)


def _fmt(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def plain(md: str) -> str:
    md = LINK.sub(r"\1", md)
    return re.sub(r"\*\*|`", "", md).strip()


def sections(lines):
    """'## 제목' -> 그 아래 줄들 (### 하위 섹션 포함). 코드 블록 안의 #은 무시."""
    secs, cur, fence = {}, None, False
    order = []
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        if not fence and ln.startswith("## "):
            cur = ln[3:].strip()
            secs[cur] = []
            order.append(cur)
            continue
        if cur is not None:
            secs[cur].append(ln)
    return secs, order


def bullets(lines, limit):
    """최상위 글머리표만, 이어지는 줄은 합친다."""
    items, fence = [], False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if ln.startswith("- "):
            items.append(ln[2:].strip())
        elif items and ln.startswith("  ") and not ln.strip().startswith("-") and ln.strip():
            items[-1] += " " + ln.strip()
    if not items:  # 글머리표가 없으면 문단을 쓴다
        items = [l.strip() for l in lines
                 if l.strip() and not l.startswith(("#", "|", ">", "```", "    "))]
    return items[:limit]


def git_date(rel: str):
    out = subprocess.run(
        ["git", "log", "--diff-filter=A", "--follow", "--format=%aI", "--", rel],
        cwd=ROOT, capture_output=True, text=True).stdout.split()
    if not out:
        return datetime.now(KST).date().isoformat()
    return datetime.fromisoformat(out[-1]).astimezone(KST).date().isoformat()


def read_categories():
    """README 목차의 '### 이름' 아래 링크로 디렉토리 → 표시 이름."""
    names = {}
    cur = None
    for ln in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("### "):
            cur = ln[4:].strip()
        elif cur:
            m = LINK.search(ln)
            if m and "/" in m.group(2):
                names.setdefault(m.group(2).split("/")[0], cur)
    return names


def parse(path: Path, catnames):
    rel = path.relative_to(ROOT).as_posix()
    lines = path.read_text(encoding="utf-8").splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), path.stem)

    date, summary = None, None
    for ln in lines:
        m = re.match(r">\s*날짜:\s*(\d{4}-\d{2}-\d{2})", ln)
        if m:
            date = m.group(1)
        m = re.match(r">\s*(?:한 줄 요약:\s*)?(.+)", ln)
        if m and summary is None and not ln.lstrip("> ").startswith("날짜"):
            summary = m.group(1).strip()
    secs, order = sections(lines)
    if summary is None:
        summary = next((l for l in lines[1:] if l.strip() and not l.startswith("#")), "")

    key_sec = "핵심 내용" if "핵심 내용" in secs else next(
        (s for s in order if s not in ("출처", "관련 노트", "왜 중요한가")), None)
    points = bullets(secs.get(key_sec, []), 5) if key_sec else []
    why = bullets(secs.get("왜 중요한가", []), 4)

    src_lines = secs.get("출처") or lines
    sources, seen = [], set()
    for ln in src_lines:
        for m in LINK.finditer(ln):
            url = m.group(2)
            if url.startswith("http") and url not in seen:
                seen.add(url)
                sources.append({"t": plain(m.group(1)), "u": url})
    cat = rel.split("/")[0]
    return {
        "id": path.stem,
        "title": plain(title),
        "cat": cat,
        "catName": catnames.get(cat, cat),
        "date": date or git_date(rel),
        "summary": inline(summary),
        "summaryText": plain(summary),
        "points": [inline(p) for p in points],
        "why": [inline(w) for w in why],
        "sources": sources[:6],
        "gh": REPO + rel,
    }


def main():
    catnames = read_categories()
    notes = [parse(p, catnames) for p in sorted(ROOT.glob("*/*.md"))
             if p.parent.name not in SKIP_DIRS]
    notes.sort(key=lambda n: (n["date"], n["id"]), reverse=True)
    data = json.dumps(notes, ensure_ascii=False).replace("</", "<\\/")
    tpl = (ROOT / "scripts" / "site_template.html").read_text(encoding="utf-8")
    out = tpl.replace("/*__NOTES__*/[]", data)
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "index.html").write_text(out, encoding="utf-8")
    print(f"site/index.html: 노트 {len(notes)}개")


if __name__ == "__main__":
    main()
