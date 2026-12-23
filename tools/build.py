#!/usr/bin/env python3
"""Build the static portfolio from content/*.md.

Each content/<slug>.md starts with a front-matter block:
---
title: SkyCheck
summary: One line.
year: 2026
tags: [ESP32-S3, MQTT, Python]
role: Hardware + firmware
team: Saleh, Ahmed
repo: https://github.com/saleh-khaled-eng/SkyCheck
video: https://youtu.be/...
order: 1
---
Markdown body.

"card" is the short line under the project on the home page.
Captions: add caption_cover, caption_1, caption_2... (image file name without extension).
"hidden: true" keeps a project off the site.
Images live in assets/<slug>/ (cover.png or cover.jpg, plus any others).
clip.mp4 + clip-poster.jpg in the same folder add a short silent video (caption_clip).
Run: python3 tools/build.py   (writes index.html and projects/<slug>/index.html)
"""
import hashlib
import html
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Saleh Khaled"
TITLE = "Electrical Engineer · IoT & Embedded Systems · RF"
EMAIL = "saleh.khaled.510@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/saleh-khaled-a48b70276"
SITE = "https://saleh-khaled-eng.github.io"
# changes with the stylesheet, so browsers never show a new page with old styles
with open(os.path.join(ROOT, "style.css"), "rb") as f:
    CSS_VERSION = hashlib.sha1(f.read()).hexdigest()[:8]
GITHUB = "https://github.com/saleh-khaled-eng"
IMG_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")


def parse(path):
    text = open(path, encoding="utf-8").read().lstrip("\ufeff")
    meta, body = {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            if ":" not in line or line.strip().startswith("#"):
                continue
            k, v = line.split(":", 1)
            v = v.strip().strip('"').strip("'")
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
            meta[k.strip().lower()] = v
    return meta, body


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1" loading="lazy">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def md(body):
    out, para, lst = [], [], None

    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []
        if lst:
            out.append(f"<{lst[0]}>" + "".join(f"<li>{inline(i)}</li>" for i in lst[1]) + f"</{lst[0]}>")
            lst = None

    for raw in body.splitlines():
        line = raw.rstrip()
        h = re.match(r"^(#{1,4})\s+(.*)", line)
        ul = re.match(r"^\s*[-*]\s+(.*)", line)
        ol = re.match(r"^\s*\d+[.)]\s+(.*)", line)
        if not line.strip():
            flush()
        elif h:
            flush()
            lvl = min(len(h.group(1)) + 1, 4)
            out.append(f"<h{lvl}>{inline(h.group(2))}</h{lvl}>")
        elif ul or ol:
            if para:
                out.append("<p>" + inline(" ".join(para)) + "</p>")
                para = []
            kind = "ul" if ul else "ol"
            if not lst or lst[0] != kind:
                flush()
                lst = [kind, []]
            lst[1].append((ul or ol).group(1))
        else:
            if lst:
                flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


def images(slug):
    d = os.path.join(ROOT, "assets", slug)
    if not os.path.isdir(d):
        return None, []
    files = sorted(f for f in os.listdir(d) if f.lower().endswith(IMG_EXT) and not f.startswith("clip"))
    cover = next((f for f in files if f.lower().startswith("cover")), files[0] if files else None)
    rest = [f for f in files if f != cover]
    return cover, rest


ICON_IN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/></svg>'
ICON_GH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.1c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.9 1.3 1.9 1.3 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0c2.3-1.5 3.3-1.2 3.3-1.2.7 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3.5 6 8.5 7 8.5-7"/></svg>'


def caption(p, filename):
    """Text of caption_<file name without extension> from the front matter."""
    return html.escape(p.get("caption_" + os.path.splitext(filename)[0].lower(), "") if filename else "")


def figure(p, filename, cls=""):
    cap = caption(p, filename)
    src = f'../../assets/{p["slug"]}/{filename}'
    return (f'<figure{cls}><img src="{src}" alt="{cap}" loading="lazy">'
            + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>")


def clip(p):
    """Short silent video; nothing but the poster loads until the visitor presses play."""
    base = f'assets/{p["slug"]}/clip'
    if not os.path.isfile(os.path.join(ROOT, base + ".mp4")):
        return ""
    cap = caption(p, "clip.mp4")
    return (f'<figure class="clip"><video src="../../{base}.mp4" poster="../../{base}-poster.jpg" aria-label="{cap}"'
            ' controls muted loop playsinline preload="none"></video>'
            + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>")


def page(title, body, depth, desc, path=""):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:image" content="{SITE}/assets/share-card-light.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{NAME}, Engineering Portfolio">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.ico" sizes="32x32">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css?v={CSS_VERSION}">
</head>
<body>
<header class="top">
  <a class="brand" href="{up}">
    <span class="name">{NAME}</span>
    <span class="role">{html.escape(TITLE)}</span>
  </a>
  <nav>
    <a href="{up}#projects">Projects</a>
    <a class="icon" href="{LINKEDIN}" aria-label="LinkedIn">{ICON_IN}</a>
    <a class="icon" href="{GITHUB}" aria-label="GitHub">{ICON_GH}</a>
    <a class="icon" href="mailto:{EMAIL}" aria-label="Email">{ICON_MAIL}</a>
  </nav>
</header>
<main>
{body}
</main>
<footer>
  <span>{NAME} · {html.escape(TITLE)}</span>
  <span><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a><a href="mailto:{EMAIL}">Email</a></span>
</footer>
</body>
</html>
"""


def main():
    cdir = os.path.join(ROOT, "content")
    projects = []
    for f in sorted(os.listdir(cdir)):
        if not f.endswith(".md"):
            continue
        slug = f[:-3]
        meta, body = parse(os.path.join(cdir, f))
        if str(meta.get("hidden", "")).lower() == "true":
            continue
        meta["slug"] = slug
        meta["body"] = body
        meta["cover"], meta["gallery"] = images(slug)
        projects.append(meta)

    def key(p):
        try:
            return (int(p.get("order", 99)), p["slug"])
        except ValueError:
            return (99, p["slug"])

    projects.sort(key=key)

    cards = []
    for i, p in enumerate(projects):
        # end with rows of two larger cards when rows of three would leave gaps
        halves = {0: 0, 1: 4, 2: 2}[(len(projects) - 3) % 3]
        wide = i >= 3 and i >= len(projects) - halves
        cls = "card feature" if i == 0 else "card wide" if wide else "card"
        img = (f'<img src="assets/{p["slug"]}/{p["cover"]}" alt="{html.escape(p.get("title", p["slug"]))}" loading="lazy">'
               if p["cover"] else '<div class="ph"></div>')
        cards.append(f'<a class="{cls}" href="projects/{p["slug"]}/"><div class="thumb">{img}</div>'
                     f'<span class="ctitle">{html.escape(p.get("title", p["slug"]))}</span>'
                     + (f'<span class="ccap">{html.escape(p["card"])}</span>' if p.get("card") else "") + "</a>")
    index = f'<section id="projects" class="grid">\n' + "\n".join(cards) + "\n</section>"
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(
        page(f"{NAME} · Engineering Portfolio", index, 0, f"{NAME}, {TITLE}. Selected engineering projects."))

    pdir = os.path.join(ROOT, "projects")
    if os.path.isdir(pdir):
        shutil.rmtree(pdir)
    for i, p in enumerate(projects):
        s = p["slug"]
        tags = p.get("tags") or []
        if isinstance(tags, str):
            tags = [t.strip() for t in tags.split(",") if t.strip()]
        facts = []
        for label, k in (("Year", "year"), ("Role", "role"), ("Team", "team")):
            if p.get(k):
                facts.append(f"<div><dt>{label}</dt><dd>{html.escape(str(p[k]))}</dd></div>")
        links = []
        if p.get("repo") and p["repo"].lower() != "none":
            links.append(f'<a class="btn" href="{p["repo"]}">{ICON_GH} Source code</a>')
        if p.get("video") and p["video"].lower() != "none":
            links.append(f'<a class="btn" href="{p["video"]}">▶ Watch demo</a>')
        hero = figure(p, p["cover"], ' class="hero"') if p["cover"] else ""
        gal = "".join(figure(p, g) for g in p["gallery"])
        prev_p = projects[i - 1] if i > 0 else projects[-1]
        next_p = projects[(i + 1) % len(projects)]
        body = f"""<article class="project">
  <a class="back" href="../../">← All projects</a>
  <h1>{html.escape(p.get('title', s))}</h1>
  <p class="summary">{html.escape(p.get('summary', ''))}</p>
  <div class="tags">{''.join(f'<span>{html.escape(t)}</span>' for t in tags)}</div>
  {hero}
  <div class="layout">
    <aside><dl>{''.join(facts)}</dl><div class="links">{''.join(links)}</div></aside>
    <div class="prose">{md(p['body'])}</div>
  </div>
  {clip(p)}
  {f'<div class="gallery">{gal}</div>' if gal else ''}
  <nav class="pager">
    <a href="../{prev_p['slug']}/">← {html.escape(prev_p.get('title', prev_p['slug']))}</a>
    <a href="../{next_p['slug']}/">{html.escape(next_p.get('title', next_p['slug']))} →</a>
  </nav>
</article>"""
        os.makedirs(os.path.join(ROOT, "projects", s), exist_ok=True)
        open(os.path.join(ROOT, "projects", s, "index.html"), "w", encoding="utf-8").write(
            page(f"{p.get('title', s)} · {NAME}", body, 2, p.get("summary", ""), f"projects/{s}/"))
    print(f"built {len(projects)} projects")


if __name__ == "__main__":
    sys.exit(main())
