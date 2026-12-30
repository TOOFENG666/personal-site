#!/usr/bin/env python3
"""Static blog builder: posts/*.md -> dist/ (Cloudflare Pages output).
Stdlib only. Run: python3 build.py
"""
import html, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).parent
POSTS = ROOT / "posts"
DIST = ROOT / "dist"
SITE = {"title": "too 的技术笔记", "desc": "AI 大模型、免费工具与建站折腾记录"}

def parse_post(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    meta.setdefault("slug", path.stem)
    meta.setdefault("category", "未分类")
    meta.setdefault("date", "")
    meta.setdefault("summary", "")
    meta["body"] = body.strip()
    return meta

def inline(s):
    s = html.escape(s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img alt="\1" src="\2" loading="lazy">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

def md_to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i]); i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
        elif re.match(r"^#{1,4} ", line):
            n = len(line) - len(line.lstrip("#"))
            out.append(f"<h{n}>{inline(line[n+1:])}</h{n}>")
        elif line.startswith("> "):
            out.append(f"<blockquote>{inline(line[2:])}</blockquote>")
        elif re.match(r"^\s*[-*] ", line):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*] ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^[-*] ', '', lines[i].strip()))}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        elif re.match(r"^\s*\d+\. ", line):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\d+\. ', '', lines[i].strip()))}</li>"); i += 1
            out.append("<ol>" + "".join(items) + "</ol>"); continue
        elif line.strip() in ("---", "***"):
            out.append("<hr>")
        elif line.strip():
            buf = [line]
            while i + 1 < len(lines) and lines[i+1].strip() and not re.match(r"^(#{1,4} |> |```|\s*[-*] |\s*\d+\. )", lines[i+1]):
                i += 1; buf.append(lines[i])
            out.append(f"<p>{inline(' '.join(buf))}</p>")
        i += 1
    return "\n".join(out)

def page(title, body, depth=0):
    p = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · {SITE['title']}</title>
<meta name="description" content="{SITE['desc']}">
<link rel="stylesheet" href="{p}style.css"></head>
<body>
<header><a class="logo" href="{p}index.html">{SITE['title']}</a>
<nav><a href="{p}index.html">文章</a><a href="{p}about.html">关于</a>
<button id="theme" aria-label="切换深浅色">◐</button></nav></header>
<main>{body}</main>
<footer>© too · 用 Cloudflare Pages 免费托管 · 文章源文件在 GitHub</footer>
<script src="{p}app.js"></script></body></html>"""

def main():
    posts = sorted((parse_post(p) for p in POSTS.glob("*.md")),
                   key=lambda m: m["date"], reverse=True)
    if DIST.exists(): shutil.rmtree(DIST)
    (DIST / "posts").mkdir(parents=True)
    for f in (ROOT / "static").iterdir():
        shutil.copy(f, DIST / f.name)
    if (ROOT / "downloads").exists():
        shutil.copytree(ROOT / "downloads", DIST / "downloads")
    cats = sorted({p["category"] for p in posts})
    cards = "\n".join(
        f'<article class="card" data-cat="{html.escape(p["category"])}" '
        f'data-text="{html.escape(p["title"] + p["summary"])}">'
        f'<div class="meta">{p["date"]} · {html.escape(p["category"])}</div>'
        f'<h2><a href="posts/{p["slug"]}.html">{html.escape(p["title"])}</a></h2>'
        f'<p>{html.escape(p["summary"])}</p></article>' for p in posts)
    filters = '<button class="chip active" data-filter="全部">全部</button>' + "".join(
        f'<button class="chip" data-filter="{html.escape(c)}">{html.escape(c)}</button>' for c in cats)
    index = f"""<section class="hero"><h1>{SITE['title']}</h1><p>{SITE['desc']}</p>
<input id="search" type="search" placeholder="搜索文章…"></section>
<div class="chips">{filters}</div><section id="list">{cards}</section>
<p id="empty" hidden>没有找到文章。</p>"""
    (DIST / "index.html").write_text(page("首页", index), encoding="utf-8")
    for idx, p in enumerate(posts):
        prev = posts[idx-1] if idx > 0 else None
        nxt = posts[idx+1] if idx + 1 < len(posts) else None
        nav = '<nav class="postnav">'
        if prev: nav += f'<a href="{prev["slug"]}.html">← {html.escape(prev["title"])}</a>'
        if nxt: nav += f'<a href="{nxt["slug"]}.html">{html.escape(nxt["title"])} →</a>'
        nav += "</nav>"
        body = (f'<article class="post"><div class="meta">{p["date"]} · {html.escape(p["category"])}</div>'
                f'<h1>{html.escape(p["title"])}</h1>{md_to_html(p["body"])}</article>{nav}')
        (DIST / "posts" / f'{p["slug"]}.html').write_text(page(p["title"], body, 1), encoding="utf-8")
    about = "<article class='post'><h1>关于</h1><p>自由职业内容创作者，折腾 AI 大模型、免费工具和个人网站。这里记录踩过的坑和能用的办法。</p></article>"
    (DIST / "about.html").write_text(page("关于", about), encoding="utf-8")
    print(f"built {len(posts)} posts -> {DIST}")

if __name__ == "__main__":
    main()
