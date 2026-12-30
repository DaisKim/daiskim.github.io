#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DaisKim 보안·AI 노트 — static site generator.

Usage:
    python3 build.py

Reads the markdown sources in content/posts/*.md (YAML front matter + body)
and regenerates the static GitHub Pages site:
    index.html, posts/<slug>/index.html, category/<key>/index.html,
    404.html, feed.xml, sitemap.xml, robots.txt, search.json

Dependencies: pyyaml, markdown   (pip install pyyaml markdown)
"""
from __future__ import annotations

import html as htmllib
import json
import math
import re
import shutil
import sys
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path

import yaml

try:
    import markdown
except ImportError:  # pragma: no cover
    sys.exit("Missing dependency. Run: pip install pyyaml markdown")

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "content" / "posts"
KST = timezone(timedelta(hours=9))

SITE = {
    "name": "DaisKim 보안·AI 노트",
    "url": "https://daiskim.github.io",
    "description": "정보보안 취약점·해킹 사고와 온프레미스 AI 인프라 동향을 실무 눈높이로 정리한 기록. 공개 자료를 바탕으로 기준일과 출처를 함께 적습니다.",
    "author": "DaisKim",
    "author_url": "https://github.com/DaisKim",
    "default_og": "/assets/img/og-default.png",
}

CATEGORIES = [
    {
        "key": "보안",
        "slug": "security",
        "label": "보안",
        "title": "보안 글",
        "description": "정보보안 취약점, 해킹·개인정보 유출 사고, 보안 업데이트와 대응 방법을 정리한 글.",
    },
    {
        "key": "AI",
        "slug": "ai",
        "label": "AI",
        "title": "AI 글",
        "description": "온프레미스 LLM, 추론 엔진, AI 인프라 동향을 정기적으로 정리한 브리핑.",
    },
]
CAT_BY_KEY = {c["key"]: c for c in CATEGORIES}
CAT_SLUG = {c["key"]: c["slug"] for c in CATEGORIES}

ICON_SHIELD = (
    '<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" '
    'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 3l7 3v5c0 4.4-2.9 8.4-7 9.8-4.1-1.4-7-5.4-7-9.8V6l7-3z"/>'
    '<path d="M9.2 12.2l2 2 3.6-3.8"/></svg>'
)
ICON_AI = (
    '<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" '
    'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="7" y="7" width="10" height="10" rx="2"/>'
    '<path d="M9.5 3v3M14.5 3v3M9.5 18v3M14.5 18v3M3 9.5h3M3 14.5h3M18 9.5h3M18 14.5h3"/>'
    '<path d="M10.2 12h.01M13.8 12h.01"/></svg>'
)
ICON_SEARCH = (
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>'
)
ICON_MOON = (
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a6.6 6.6 0 0 0 9.8 9.8z"/></svg>'
)
ICON_SUN = (
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.9 4.9l1.6 1.6M17.5 17.5l1.6 1.6'
    'M2.5 12h2.2M19.3 12h2.2M4.9 19.1l1.6-1.6M17.5 6.5l1.6-1.6"/></svg>'
)
ICON_RSS = (
    '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M5 11a8 8 0 0 1 8 8M5 5a14 14 0 0 1 14 14"/><circle cx="6" cy="18" r="1.4" fill="currentColor"/></svg>'
)
ICON_LIST = (
    '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M8 6h12M8 12h12M8 18h12"/><path d="M3.6 6h.01M3.6 12h.01M3.6 18h.01" stroke-width="2.8"/></svg>'
)
ICON_GRID = (
    '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="3" y="3" width="7.5" height="7.5" rx="1.6"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.6"/>'
    '<rect x="3" y="13.5" width="7.5" height="7.5" rx="1.6"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.6"/></svg>'
)

MD = markdown.Markdown(
    extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"],
    extension_configs={"toc": {"permalink": False, "toc_depth": "2-2"}},
)


def esc(s) -> str:
    return htmllib.escape(str(s), quote=True)


def parse_date(v) -> date:
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    return datetime.strptime(str(v)[:10], "%Y-%m-%d").date()


def parse_datetime(v) -> datetime:
    if isinstance(v, datetime):
        dt = v
    else:
        s = str(v).strip()
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=KST)
    return dt


def date_ko(d: date) -> str:
    return f"{d.year}년 {d.month}월 {d.day}일"


def rfc822(d: date) -> str:
    dt = datetime(d.year, d.month, d.day, 9, 0, 0, tzinfo=KST)
    return format_datetime(dt)


def clean_md_text(md_text: str) -> str:
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md_text)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"[#>*_`|~\-]+", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


# --------------------------------------------------------------------------- #
# Markdown preprocessing
# --------------------------------------------------------------------------- #

# A list item that starts a new top-level list (up to 3 spaces of indentation).
_LIST_ITEM_RE = re.compile(r"^\s{0,3}(?:[-*+]|\d+\.)\s+")
# Any list item line, including nested ones, used to classify the previous line.
_ANY_LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
_ATX_HEADING_RE = re.compile(r"^\s{0,3}#{1,6}(?:\s|$)")
_BLOCKQUOTE_RE = re.compile(r"^\s{0,3}>")
_TABLE_ROW_RE = re.compile(r"^\s*\|")
_HR_RE = re.compile(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$")
_HTML_LINE_RE = re.compile(r"^\s{0,3}<(?:/?[A-Za-z][A-Za-z0-9-]*(?:\s|/?>|$)|!--)")
_FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")


def _is_block_start(line: str) -> bool:
    """True when the line already begins a block (list, heading, quote, table, rule, HTML)."""
    return bool(
        _ANY_LIST_ITEM_RE.match(line)
        or _ATX_HEADING_RE.match(line)
        or _BLOCKQUOTE_RE.match(line)
        or _TABLE_ROW_RE.match(line)
        or _HR_RE.match(line)
        or _HTML_LINE_RE.match(line)
    )


def preprocess_markdown(md_text: str) -> str:
    """Ensure a blank line separates a plain paragraph line from a following list item.

    Python-Markdown (with sane_lists) only recognises a list when a blank line
    precedes it. Posts often put a bold lead-in line such as
    ``**홈페이지 운영자와 기업**`` directly above ``1. ...``; without the blank
    line the items collapse into the preceding paragraph. Fenced code blocks
    (``` or ~~~) are left untouched.
    """
    lines = md_text.split("\n")
    out = []
    fence_char = None  # fence character while inside a fenced code block
    fence_len = 0
    for line in lines:
        if fence_char is None:
            fm = _FENCE_OPEN_RE.match(line)
            # A backtick fence's info string may not contain a backtick.
            if fm and not (fm.group(1)[0] == "`" and "`" in fm.group(2)):
                fence_char = fm.group(1)[0]
                fence_len = len(fm.group(1))
                out.append(line)
                continue
            prev = out[-1] if out else ""
            if (
                _LIST_ITEM_RE.match(line)
                and prev.strip()
                and not _is_block_start(prev)
            ):
                out.append("")
            out.append(line)
        else:
            out.append(line)
            close = re.match(
                r"^\s{0,3}(%s{%d,})\s*$" % (re.escape(fence_char), fence_len), line
            )
            if close:
                fence_char = None
                fence_len = 0
    return "\n".join(out)


# Bare URLs written as plain text (e.g. "- 시놀로지 공지: https://...") are not
# auto-linked by Python-Markdown, so linkify them after HTML conversion: only
# text nodes outside <a>, <code>, <pre>, <script> and <style> are touched.
_BARE_URL_RE = re.compile(r"https?://[A-Za-z0-9\-._~:/?#\[\]@!$&()*+,;=%]+")
_HTML_TOKEN_RE = re.compile(r"<!--.*?-->|<[^>]*>", re.S)
_TAG_OPEN_RE = re.compile(r"^<\s*([A-Za-z][A-Za-z0-9:-]*)")
_TAG_CLOSE_RE = re.compile(r"^<\s*/\s*([A-Za-z][A-Za-z0-9:-]*)\s*>")
_VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
_AUTOLINK_SKIP_TAGS = {"a", "code", "pre", "script", "style", "textarea", "kbd", "samp", "svg"}
_URL_TRAILING_PUNCT = ".,;:!?。、，；：！？”’…"
_URL_BRACKET_PAIRS = {")": "(", "]": "[", "}": "{"}


def _split_url_trailing(url: str):
    """Detach sentence punctuation and unbalanced closing brackets from a URL."""
    trail = ""
    while url:
        ch = url[-1]
        if ch in _URL_TRAILING_PUNCT:
            url, trail = url[:-1], ch + trail
            continue
        opener = _URL_BRACKET_PAIRS.get(ch)
        if opener and url.count(ch) > url.count(opener):
            url, trail = url[:-1], ch + trail
            continue
        break
    return url, trail


def _linkify_text_node(text_html: str) -> str:
    if "http://" not in text_html and "https://" not in text_html:
        return text_html
    text = htmllib.unescape(text_html)
    out = []
    pos = 0
    for m in _BARE_URL_RE.finditer(text):
        url, trail = _split_url_trailing(m.group(0))
        out.append(htmllib.escape(text[pos:m.start()], quote=False))
        out.append(
            f'<a href="{htmllib.escape(url, quote=True)}">'
            f'{htmllib.escape(url, quote=False)}</a>'
        )
        out.append(htmllib.escape(trail, quote=False))
        pos = m.end()
    out.append(htmllib.escape(text[pos:], quote=False))
    return "".join(out)


def autolink_bare_urls(html_text: str) -> str:
    """Wrap plain-text http(s) URLs in <a> tags without touching existing markup."""
    if "http://" not in html_text and "https://" not in html_text:
        return html_text
    out = []
    skip_stack = []
    pos = 0
    for m in _HTML_TOKEN_RE.finditer(html_text):
        token = m.group(0)
        if m.start() > pos:
            text = html_text[pos:m.start()]
            out.append(text if skip_stack else _linkify_text_node(text))
        out.append(token)
        pos = m.end()
        if token.startswith("<!--"):
            continue
        close = _TAG_CLOSE_RE.match(token)
        if close:
            name = close.group(1).lower()
            for i in range(len(skip_stack) - 1, -1, -1):
                if skip_stack[i] == name:
                    del skip_stack[i:]
                    break
            continue
        if token.rstrip().endswith("/>"):
            continue
        opening = _TAG_OPEN_RE.match(token)
        if opening:
            name = opening.group(1).lower()
            if name in _AUTOLINK_SKIP_TAGS and name not in _VOID_TAGS:
                skip_stack.append(name)
    if pos < len(html_text):
        text = html_text[pos:]
        out.append(text if skip_stack else _linkify_text_node(text))
    return "".join(out)


def render_markdown(md_text: str) -> str:
    MD.reset()
    out = MD.convert(preprocess_markdown(md_text))
    # bare URLs become links; then external links open in a new tab
    out = autolink_bare_urls(out)
    def add_target(m):
        tag = m.group(0)
        if "target=" in tag:
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener noreferrer">'

    out = re.sub(r'<a href="https?://[^"]*"[^>]*>', add_target, out)
    # wrap tables so wide tables scroll horizontally on small screens
    out = out.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # standalone images become figures
    out = re.sub(
        r'<p><img ([^>]*?) /></p>',
        r'<figure class="post-figure"><img \1 loading="lazy" decoding="async" /></figure>',
        out,
    )
    return out


def extract_toc(html_text: str):
    items = []
    for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', html_text, flags=re.S):
        hid, inner = m.group(1), re.sub(r"<[^>]+>", "", m.group(2))
        items.append((hid, htmllib.unescape(inner).strip()))
    return items


def load_posts():
    posts = []
    for path in sorted(POSTS_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, flags=re.S)
        if not m:
            raise SystemExit(f"Missing front matter: {path}")
        fm = yaml.safe_load(m.group(1)) or {}
        body_md = m.group(2).strip() + "\n"
        if "title" not in fm or "date" not in fm:
            raise SystemExit(f"Front matter needs title and date: {path}")
        category = fm.get("category", "보안")
        if category not in CAT_BY_KEY:
            raise SystemExit(f"Unknown category {category!r} in {path}")
        slug = fm.get("slug") or path.stem
        body_html = render_markdown(body_md)
        text_only = re.sub(r"<[^>]+>", " ", body_html)
        text_only = htmllib.unescape(re.sub(r"\s+", " ", text_only)).strip()
        chars = len(re.sub(r"\s", "", text_only))
        post = {
            "slug": slug,
            "title": str(fm["title"]).strip(),
            "date": parse_date(fm["date"]),
            "updated": parse_date(fm.get("updated") or fm["date"]),
            "updated_at": parse_datetime(fm["updated_at"]) if fm.get("updated_at") else parse_datetime(f"{str(fm['date'])[:10]}T00:00:00+09:00"),
            "category": category,
            "tags": [str(t) for t in (fm.get("tags") or [])],
            "excerpt": str(fm.get("excerpt") or "").strip(),
            "thumbnail": fm.get("thumbnail"),
            "source": fm.get("source") or {},
            "body_md": body_md,
            "html": body_html,
            "toc": extract_toc(body_html),
            "chars": chars,
            "reading_time": max(1, math.ceil(chars / 500)),
            "url": f"/posts/{slug}/",
            "plain": text_only,
        }
        posts.append(post)
    # newest first; ties broken by second-level update time, then slug
    posts.sort(key=lambda p: (p["date"], p["updated_at"], p["slug"]), reverse=True)
    return posts


def reading_label(p):
    return f"약 {p['reading_time']}분 읽기"


def category_badge(p):
    cls = CAT_SLUG[p["category"]]
    return f'<span class="badge badge--{cls}">{esc(p["category"])}</span>'


PAGE_SIZE = 10


def view_toggle_html():
    """Segmented list/card view switch; state is kept on <html data-view> + localStorage."""
    return (
        '<div class="view-toggle" role="group" aria-label="보기 방식">\n'
        f'      <button class="view-btn is-active" type="button" data-view="list" aria-pressed="true">{ICON_LIST}<span>리스트</span></button>\n'
        f'      <button class="view-btn" type="button" data-view="card" aria-pressed="false">{ICON_GRID}<span>카드</span></button>\n'
        '    </div>'
    )


def pagination_block():
    """Pagination nav (filled by site.js) plus a tiny inline script that hides cards
    beyond the first page immediately, before site.js loads, to avoid a flash of all posts."""
    init = (
        '<script>(function(){try{var g=document.getElementById(\'postGrid\');if(!g)return;'
        'var p=parseInt(new URLSearchParams(location.search).get(\'page\')||\'1\',10);if(!(p>0))p=1;'
        'var c=g.querySelectorAll(\'.card\');for(var i=0;i<c.length;i++){'
        'if(i<(p-1)*' + str(PAGE_SIZE) + '||i>=p*' + str(PAGE_SIZE) + ')c[i].hidden=true;}}catch(e){}})();</script>'
    )
    return f'<nav class="pagination" id="pagination" aria-label="글 목록 페이지" hidden></nav>\n{init}'


# --------------------------------------------------------------------------- #
# HTML partials
# --------------------------------------------------------------------------- #

def page_head(
    *,
    title,
    description,
    canonical_path,
    og_type="website",
    image=None,
    published=None,
    modified=None,
    section=None,
    keywords=None,
    jsonld=None,
    noindex=False,
    active="all",
):
    full_title = title if SITE["name"] in title else f"{title} | {SITE['name']}"
    url = SITE["url"] + canonical_path
    og_image = image or SITE["default_og"]
    og_image_url = SITE["url"] + og_image
    kw = ", ".join(keywords or [])
    ld = ""
    if jsonld:
        ld = (
            '<script type="application/ld+json">'
            + json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/")
            + "</script>\n"
        )
    article_meta = ""
    if og_type == "article":
        article_meta = (
            f'<meta property="article:published_time" content="{published}">\n'
            f'<meta property="article:modified_time" content="{modified or published}">\n'
            f'<meta property="article:section" content="{esc(section or "")}">\n'
        )
        for t in keywords or []:
            article_meta += f'<meta property="article:tag" content="{esc(t)}">\n'
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow">'
    return f"""<!DOCTYPE html>
<html lang="ko" data-theme="light" data-view="list">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="EU8jTkCPPRSGf2YhHaOmTQ7UtXxF7EiMVSjIgNGC6q0">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
{f'<meta name="keywords" content="{esc(kw)}">' if kw else ''}
<meta name="author" content="{esc(SITE['author'])}">
{robots}
<link rel="canonical" href="{esc(url)}">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:locale" content="ko_KR">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{esc(og_image_url)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(SITE['name'])}">
{article_meta}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(og_image_url)}">
<link rel="alternate" type="application/rss+xml" title="{esc(SITE['name'])} RSS" href="{SITE['url']}/feed.xml">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/style.css">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f6f7fb">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0e1016">
<script>(function(){{try{{var t=localStorage.getItem('daiskim-theme');if(t!=='dark'&&t!=='light'){{t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}}document.documentElement.setAttribute('data-theme',t);var v=localStorage.getItem('daiskim-view');document.documentElement.setAttribute('data-view',v==='card'?'card':'list');}}catch(e){{}}}})();</script>
{ld}</head>
<body>
<a class="skip-link" href="#main">본문으로 건너뛰기</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="/" aria-label="{esc(SITE['name'])} 홈">
      <span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.4-2.9 8.4-7 9.8-4.1-1.4-7-5.4-7-9.8V6l7-3z"/><path d="M9.2 12.2l2 2 3.6-3.8"/></svg></span>
      <span class="brand-text">DaisKim <span class="brand-sub">보안·AI 노트</span></span>
    </a>
    <nav class="site-nav" aria-label="주 메뉴">
      <a href="/" data-nav="all"{' class="is-active" aria-current="page"' if active == 'all' else ''}>전체</a>
      <a href="/category/security/" data-nav="security"{' class="is-active" aria-current="page"' if active == 'security' else ''}>보안</a>
      <a href="/category/ai/" data-nav="ai"{' class="is-active" aria-current="page"' if active == 'ai' else ''}>AI</a>
      <a href="/#search" class="nav-search" id="navSearch">{ICON_SEARCH}<span>검색</span></a>
    </nav>
    <button class="theme-toggle" id="themeToggle" type="button" aria-label="다크 모드로 전환" title="다크/라이트 모드 전환">
      <span class="icon-moon">{ICON_MOON}</span><span class="icon-sun">{ICON_SUN}</span>
    </button>
  </div>
</header>
<main id="main">
{{MAIN}}
</main>
<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <strong>{esc(SITE['name'])}</strong>
      <p>{esc(SITE['description'])}</p>
    </div>
    <div class="footer-links">
      <a href="/">홈</a>
      <a href="/category/security/">보안</a>
      <a href="/category/ai/">AI</a>
      <a href="/feed.xml">RSS {ICON_RSS}</a>
      <a href="/sitemap.xml">사이트맵</a>
    </div>
    <p class="footer-copy">© {date.today().year} DaisKim · 공개 자료를 바탕으로 정리한 참고용 기록입니다. 조치 전에는 각 기관의 공식 공지를 확인하세요.</p>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


def render_page(head_html: str, main_html: str) -> str:
    return head_html.replace("{MAIN}", main_html, 1)


def card_html(p) -> str:
    cls = CAT_SLUG[p["category"]]
    if p.get("thumbnail"):
        media = (
            f'<div class="card-media"><img src="{esc(p["thumbnail"])}" alt="" loading="lazy" '
            f'decoding="async" width="1200" height="630"></div>'
        )
    else:
        icon = ICON_SHIELD if cls == "security" else ICON_AI
        media = (
            f'<div class="card-media card-media--fallback card-media--{cls}" aria-hidden="true">'
            f'<span class="card-media-glow"></span><span class="card-media-icon">{icon}</span></div>'
        )
    return f"""<article class="card" data-slug="{esc(p['slug'])}" data-category="{esc(p['category'])}" data-title="{esc(p['title'])}" data-tags="{esc(' '.join(p['tags']))}" data-excerpt="{esc(p['excerpt'])}">
  <a class="card-link" href="{p['url']}">
    {media}
    <div class="card-body">
      <div class="card-meta"><span class="badge badge--{cls}">{esc(p['category'])}</span><time class="card-date" datetime="{p['date'].isoformat()}">{date_ko(p['date'])}</time></div>
      <h2 class="card-title">{esc(p['title'])}</h2>
      <p class="card-excerpt">{esc(p['excerpt'])}</p>
      <div class="card-foot"><span class="reading">{reading_label(p)}</span></div>
    </div>
  </a>
</article>"""


def build_home(posts):
    total = len(posts)
    counts = {c["key"]: sum(1 for p in posts if p["category"] == c["key"]) for c in CATEGORIES}
    cards = "\n".join(card_html(p) for p in posts)
    index = [{"s": p["slug"], "x": p["plain"].lower()} for p in posts]
    index_json = json.dumps(index, ensure_ascii=False).replace("</", "<\\/")
    tabs = [f'<button class="tab is-active" type="button" data-filter="all" aria-pressed="true">전체 <span class="tab-count">{total}</span></button>']
    for c in CATEGORIES:
        tabs.append(
            f'<button class="tab" type="button" data-filter="{esc(c["key"])}" aria-pressed="false">{esc(c["label"])} <span class="tab-count">{counts[c["key"]]}</span></button>'
        )
    tabs_html = "\n".join(tabs)
    main = f"""<section class="hero">
  <div class="hero-inner">
    <p class="hero-eyebrow">SECURITY · AI NOTES</p>
    <h1>DaisKim <span class="grad">보안·AI 노트</span></h1>
    <p class="hero-desc">정보보안 취약점과 해킹 사고, 온프레미스 AI 인프라 동향을 실무 눈높이로 정리합니다. 모든 글은 공개 자료를 바탕으로 쓰고, 기준일과 출처를 함께 적습니다.</p>
    <div class="hero-stats">
      <span><strong>{total}</strong>개 글</span>
      <span><strong>{counts.get('보안', 0)}</strong>개 보안</span>
      <span><strong>{counts.get('AI', 0)}</strong>개 AI</span>
    </div>
  </div>
</section>

<section class="controls" id="posts" aria-label="글 목록 도구">
  <div class="controls-inner">
    <div class="filter-tabs" role="group" aria-label="카테고리 선택">
      {tabs_html}
    </div>
    <label class="search-box" for="postSearch">
      {ICON_SEARCH}
      <input type="search" id="postSearch" placeholder="제목·내용·태그 검색" aria-label="글 검색" autocomplete="off" spellcheck="false">
      <kbd title="단축키">/</kbd>
    </label>
  </div>
</section>

<div class="list-meta">
  <span id="resultCount" aria-live="polite">{total}개의 글</span>
  {view_toggle_html()}
</div>

<section class="post-grid" id="postGrid" aria-label="글 목록">
{cards}
</section>
{pagination_block()}
<p class="no-results" id="noResults" hidden>검색 결과가 없습니다. 다른 키워드로 찾아보세요.</p>
<script id="searchIndex" type="application/json">{index_json}</script>
"""
    desc = SITE["description"]
    jsonld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE["name"],
        "url": SITE["url"] + "/",
        "description": desc,
        "inLanguage": "ko-KR",
        "publisher": {"@type": "Person", "name": SITE["author"], "url": SITE["author_url"]},
    }
    head = page_head(
        title=SITE["name"] + " — 정보보안·AI 실무 기록",
        description=desc,
        canonical_path="/",
        og_type="website",
        keywords=["정보보안", "보안뉴스", "취약점", "해킹", "개인정보 유출", "온프레미스 LLM", "AI 인프라"],
        jsonld=jsonld,
        active="all",
    )
    return render_page(head, main)


def build_category(cat, posts):
    cards = "\n".join(card_html(p) for p in posts) if posts else ""
    other = [c for c in CATEGORIES if c["key"] != cat["key"]]
    other_links = " ".join(
        f'<a class="chip-link" href="/category/{o["slug"]}/">{esc(o["label"])} 글 보기</a>' for o in other
    )
    main = f"""<section class="page-head">
  <div class="page-head-inner">
    <p class="hero-eyebrow">CATEGORY · {esc(cat['label'])}</p>
    <h1>{esc(cat['title'])}</h1>
    <p class="hero-desc">{esc(cat['description'])}</p>
    <p class="page-head-meta">총 <strong>{len(posts)}</strong>개 글 · {other_links}</p>
  </div>
</section>
<div class="list-meta list-meta--category" id="posts">
  <span id="resultCount" aria-live="polite">{len(posts)}개의 글</span>
  {view_toggle_html()}
</div>
<section class="post-grid post-grid--page" id="postGrid" aria-label="{esc(cat['label'])} 글 목록">
{cards}
</section>
{pagination_block()}
<p class="page-back"><a href="/">← 전체 글 보기</a></p>
"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": f"{cat['title']} | {SITE['name']}",
        "url": f"{SITE['url']}/category/{cat['slug']}/",
        "description": cat["description"],
        "inLanguage": "ko-KR",
        "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": SITE["url"] + "/"},
    }
    head = page_head(
        title=f"{cat['title']} — {SITE['name']}",
        description=cat["description"],
        canonical_path=f"/category/{cat['slug']}/",
        og_type="website",
        keywords=[cat["label"], "정보보안" if cat["key"] == "보안" else "AI"],
        jsonld=jsonld,
        active=cat["slug"],
    )
    return render_page(head, main)


def build_post(p, prev_post, next_post):
    cls = CAT_SLUG[p["category"]]
    toc_html = ""
    if len(p["toc"]) >= 3:
        items = "".join(f'<li><a href="#{esc(hid)}">{esc(text)}</a></li>' for hid, text in p["toc"])
        toc_html = f'<nav class="toc" aria-label="목차"><div class="toc-title">목차</div><ol>{items}</ol></nav>'
    tags_html = "".join(f'<span class="tag">#{esc(t)}</span>' for t in p["tags"])
    updated_html = ""
    if p["updated"] != p["date"]:
        updated_html = f'<span class="post-updated">최종 수정 {date_ko(p["updated"])}</span>'
    nav_parts = []
    if prev_post:
        nav_parts.append(
            f'<a class="post-nav-link prev" href="{prev_post["url"]}"><span class="post-nav-label">← 이전 글</span>'
            f'<span class="post-nav-title">{esc(prev_post["title"])}</span></a>'
        )
    else:
        nav_parts.append('<span class="post-nav-link is-empty" aria-hidden="true"></span>')
    if next_post:
        nav_parts.append(
            f'<a class="post-nav-link next" href="{next_post["url"]}"><span class="post-nav-label">다음 글 →</span>'
            f'<span class="post-nav-title">{esc(next_post["title"])}</span></a>'
        )
    else:
        nav_parts.append('<span class="post-nav-link is-empty" aria-hidden="true"></span>')
    post_nav = "\n".join(nav_parts)

    main = f"""<article class="post">
  <nav class="breadcrumb" aria-label="위치">
    <a href="/">홈</a><span aria-hidden="true">/</span><a href="/category/{cls}/">{esc(p['category'])}</a><span aria-hidden="true">/</span><span aria-current="page">글</span>
  </nav>
  <header class="post-header">
    <div class="post-meta">
      <a class="badge badge--{cls}" href="/category/{cls}/">{esc(p['category'])}</a>
      <time datetime="{p['date'].isoformat()}">{date_ko(p['date'])}</time>
      <span class="dot" aria-hidden="true">·</span>
      <span>{reading_label(p)}</span>
      {updated_html}
    </div>
    <h1 class="post-title">{esc(p['title'])}</h1>
  </header>
  {toc_html}
  <div class="post-body">
{p['html']}
  </div>
  <footer class="post-footer">
    <div class="post-tags" aria-label="태그">{tags_html}</div>
    <nav class="post-nav" aria-label="다른 글">
{post_nav}
    </nav>
    <p class="post-back"><a href="/">← 전체 글 목록으로</a> · <a href="/category/{cls}/">{esc(p['category'])} 글 더 보기</a></p>
  </footer>
</article>
"""
    image = p.get("thumbnail") or SITE["default_og"]
    desc = p["excerpt"] or SITE["description"]
    jsonld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": p["title"],
        "description": desc,
        "datePublished": f"{p['date'].isoformat()}T09:00:00+09:00",
        "dateModified": f"{p['updated'].isoformat()}T09:00:00+09:00",
        "inLanguage": "ko-KR",
        "url": SITE["url"] + p["url"],
        "mainEntityOfPage": {"@type": "WebPage", "@id": SITE["url"] + p["url"]},
        "image": SITE["url"] + image,
        "articleSection": p["category"],
        "keywords": p["tags"],
        "wordCount": p["chars"],
        "author": {"@type": "Person", "name": SITE["author"], "url": SITE["author_url"]},
        "publisher": {"@type": "Person", "name": SITE["author"], "url": SITE["author_url"]},
        "isPartOf": {"@type": "Blog", "name": SITE["name"], "url": SITE["url"] + "/"},
    }
    head = page_head(
        title=p["title"],
        description=desc,
        canonical_path=p["url"],
        og_type="article",
        image=image,
        published=f"{p['date'].isoformat()}T09:00:00+09:00",
        modified=f"{p['updated'].isoformat()}T09:00:00+09:00",
        section=p["category"],
        keywords=p["tags"],
        jsonld=jsonld,
        active=cls,
    )
    return render_page(head, main)


def build_404():
    main = """<section class="not-found">
  <p class="not-found-code">404</p>
  <h1>페이지를 찾을 수 없습니다</h1>
  <p>주소가 바뀌었거나 글이 삭제됐을 수 있습니다.</p>
  <p><a class="btn" href="/">전체 글 보기</a></p>
</section>
"""
    head = page_head(
        title="페이지를 찾을 수 없습니다",
        description="요청한 페이지를 찾을 수 없습니다.",
        canonical_path="/404.html",
        noindex=True,
    )
    return render_page(head, main)


def build_feed(posts):
    items = []
    for p in posts:
        link = SITE["url"] + p["url"]
        content = p["html"].replace('src="/', 'src="' + SITE["url"] + '/').replace('href="/', 'href="' + SITE["url"] + '/')
        cats = "".join(f"<category>{esc(t)}</category>" for t in ([p["category"]] + p["tags"]))
        items.append(
            f"""  <item>
    <title>{esc(p['title'])}</title>
    <link>{esc(link)}</link>
    <guid isPermaLink="true">{esc(link)}</guid>
    <pubDate>{rfc822(p['date'])}</pubDate>
    {cats}
    <description>{esc(p['excerpt'])}</description>
    <content:encoded><![CDATA[{content}]]></content:encoded>
  </item>"""
        )
    last = max(p["updated"] for p in posts)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
  <title>{esc(SITE['name'])}</title>
  <link>{SITE['url']}/</link>
  <atom:link href="{SITE['url']}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>{esc(SITE['description'])}</description>
  <language>ko</language>
  <lastBuildDate>{rfc822(last)}</lastBuildDate>
  <generator>daiskim.github.io build.py</generator>
{chr(10).join(items)}
</channel>
</rss>
"""


def build_sitemap(posts):
    urls = []
    latest = max(p["updated"] for p in posts)
    urls.append(f"  <url>\n    <loc>{SITE['url']}/</loc>\n    <lastmod>{latest.isoformat()}</lastmod>\n    <changefreq>daily</changefreq>\n    <priority>1.0</priority>\n  </url>")
    for c in CATEGORIES:
        cposts = [p for p in posts if p["category"] == c["key"]]
        if not cposts:
            continue
        cl = max(p["updated"] for p in cposts)
        urls.append(
            f"  <url>\n    <loc>{SITE['url']}/category/{c['slug']}/</loc>\n    <lastmod>{cl.isoformat()}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>"
        )
    for p in posts:
        urls.append(
            f"  <url>\n    <loc>{SITE['url']}{p['url']}</loc>\n    <lastmod>{p['updated'].isoformat()}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>"
        )
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"


def build_robots():
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE['url']}/sitemap.xml\n"


def main():
    posts = load_posts()
    if not posts:
        sys.exit("No posts found in content/posts/")

    # clean generated output
    for d in ("posts", "category"):
        target = ROOT / d
        if target.exists():
            shutil.rmtree(target)

    # homepage
    (ROOT / "index.html").write_text(build_home(posts), encoding="utf-8")

    # category pages
    for c in CATEGORIES:
        cposts = [p for p in posts if p["category"] == c["key"]]
        outdir = ROOT / "category" / c["slug"]
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / "index.html").write_text(build_category(c, cposts), encoding="utf-8")

    # post pages
    for i, p in enumerate(posts):
        prev_post = posts[i + 1] if i + 1 < len(posts) else None  # older
        next_post = posts[i - 1] if i - 1 >= 0 else None  # newer
        outdir = ROOT / "posts" / p["slug"]
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / "index.html").write_text(build_post(p, prev_post, next_post), encoding="utf-8")

    (ROOT / "404.html").write_text(build_404(), encoding="utf-8")
    (ROOT / "feed.xml").write_text(build_feed(posts), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(build_sitemap(posts), encoding="utf-8")
    (ROOT / "robots.txt").write_text(build_robots(), encoding="utf-8")
    # standalone search index (bonus: usable by external tools)
    (ROOT / "search.json").write_text(
        json.dumps([{"slug": p["slug"], "title": p["title"], "url": p["url"], "category": p["category"], "date": p["date"].isoformat(), "tags": p["tags"], "excerpt": p["excerpt"], "text": p["plain"]} for p in posts], ensure_ascii=False),
        encoding="utf-8",
    )

    # report
    by_cat = {}
    for p in posts:
        by_cat.setdefault(p["category"], []).append(p["slug"])
    print(f"Built {len(posts)} posts -> index.html, {len(posts)} post pages, {len(CATEGORIES)} category pages")
    for k, v in by_cat.items():
        print(f"  {k}: {len(v)}")
    broken = []
    for p in posts:
        for m in re.finditer(r'(?:src|href)="(/assets/[^"#?]+)"', p["html"]):
            if not (ROOT / m.group(1).lstrip("/")).exists():
                broken.append((p["slug"], m.group(1)))
    if broken:
        print("MISSING ASSETS:")
        for b in broken:
            print("  ", b)
        sys.exit(1)
    print("All referenced assets exist.")


if __name__ == "__main__":
    main()
