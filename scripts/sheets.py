"""Hand-authored sheets in the portfolio's visual language.

Content mirrors src/content in the portfolio repo (English locale).
"""
import os

from art import (PAD, ROOT, W, ascii_field, brackets, card, delay, drain_defs, esc, fit,
                 icon, mark, sheet, text, width, wrap, write_all)

# ---------------------------------------------------------------- hero

ROLES = [
    "Backend Engineer",
    "Multi-tenant APIs in NestJS and TypeScript.",
    "Cloud on AWS, infrastructure as code.",
]
STATS = [("900+", "PRs merged"), ("680+", "PRs reviewed"),
         ("55+", "repositories"), ("6", "industries served")]


def hero(t):
    H, pad = 470, 52
    name = "Leonardo Vanni"
    size = 88
    size *= (W - 2 * pad - 70) / width("display", name, size, -0.04)
    nx, base = pad, 196
    cap = base - size * 0.70
    xh = base - size * 0.49
    nw = width("display", name, size, -0.04)
    gx2 = nx + nw + 22

    field, field_css = ascii_field(t, 0, 0, W, H, seed=2.3, strength=.3, left_fade=.22)

    def guide(y, label, d):
        return (f'<g class="gd" style="{delay(d)}"><line x1="{nx - 12}" x2="{gx2}" y1="{y:.1f}" y2="{y:.1f}" '
                f'stroke="{t["fg"]}" stroke-opacity=".55" stroke-dasharray="1 0"/>'
                f'<circle cx="{nx - 12}" cy="{y:.1f}" r="1.8" fill="{t["fg"]}"/>'
                f'<circle cx="{gx2}" cy="{y:.1f}" r="1.8" fill="{t["fg"]}"/>'
                + text("mono", label, gx2 + 8, y + 3, 9, t["muted"], track=0.04) + "</g>")

    phrases = []
    for i, p in enumerate(ROLES):
        sz = 30 if i == 0 else 20
        phrases.append(
            f'<g class="ph{" ov" if i else ""}" style="{delay(i * 5)}">'
            f'{text("display", p, pad, 262, sz, t["fg"], track=-0.02)}</g>')

    sx = pad
    stats = []
    cw = (W - 2 * pad) / len(STATS)
    for i, (v, l) in enumerate(STATS):
        x = pad + i * cw
        stats.append(
            f'<g class="rise" style="{delay(0.7 + i * 0.1)}">'
            + (f'<line x1="{x - 16:.1f}" x2="{x - 16:.1f}" y1="362" y2="414" stroke="{t["line"]}"/>' if i else "")
            + text("display", v, x, 392, 34, t["fg"], track=-0.03)
            + text("mono", l.upper(), x, 410, 9, t["muted"], track=0.14) + "</g>")

    css = field_css + (
        "@keyframes rise{from{opacity:0;transform:translateY(16px)}}"
        "@keyframes gd{from{opacity:0;transform:scaleX(.2)}}"
        "@keyframes ph{0%{opacity:0;clip-path:inset(0 100% 0 0)}"
        "4%{opacity:1;clip-path:inset(0 100% 0 0)}"
        "14%,28%{opacity:1;clip-path:inset(0 0 0 0)}"
        "32%{opacity:0;clip-path:inset(0 0 0 0)}100%{opacity:0}}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        "@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(1.7)}}"
        ".rise{animation:rise .9s cubic-bezier(.22,1,.36,1) both}"
        ".gd{animation:gd .9s cubic-bezier(.22,1,.36,1) both;transform-box:fill-box;transform-origin:left}"
        ".ph{animation:ph 15s steps(40,end) infinite both}"
        ".sp{animation:spin 9s linear infinite;transform-box:fill-box;transform-origin:center}"
        ".dot{animation:pulse 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}")

    body = (
        field
        + mark(pad - 2, 24, 30)
        + text("display", "Leo Vanni", pad + 38, 46, 16, t["fg"], track=-0.03)
        + f'<circle class="dot" cx="{W - pad - 128}" cy="42.5" r="3.4" fill="{t["deep"]}"/>'
        + text("mono", "LEOVANNI.DEV", W - pad, 46, 10.5, t["muted"], "end", 0.14)
        + f'<line x1="0" x2="{W}" y1="68" y2="68" stroke="{t["line"]}"/>'
        + guide(cap, "cap height", 0.2) + guide(xh, "x-height", 0.35) + guide(base, "baseline", 0.5)
        + f'<g class="rise" style="{delay(0.1)}">'
        + text("display", name, nx, base, size, t["fg"], track=-0.04) + "</g>"
        + f'<g class="sp"><circle cx="{gx2 - 26}" cy="{cap - 15:.1f}" r="7" fill="none" stroke="{t["fg"]}" '
        f'stroke-opacity=".8" stroke-dasharray="3 3"/></g>'
        + f'<g class="rise" style="{delay(0.55)}">{"".join(phrases)}</g>'
        + f'<g class="rise" style="{delay(0.7)}">'
        + text("mono", "CHAPECÓ, SC — BRAZIL  ·  BACKEND  ·  EPICORA SOFTWARE HOUSE",
               pad, 306, 10, t["deep"], track=0.12) + "</g>"
        + f'<line x1="{pad}" x2="{W - pad}" y1="338" y2="338" stroke="{t["line"]}"/>'
        + "".join(stats))
    return sheet(W, H, body, t, css, "Leonardo Vanni, Backend Engineer")


# ---------------------------------------------------------------- buttons

BUTTONS = [
    ("portfolio", "Portfolio", "dot", True),
    ("resume", "Résumé", "download", False),
    ("linkedin", "LinkedIn", "linkedin", False),
    ("instagram", "Instagram", "instagram", False),
    ("email", "Email", "mail", False),
]


def button(label, ico, primary):
    def build(t):
        tw = width("serif", label, 14, -0.01)
        h, pad = 52, 22
        w = int(pad * 2 + 24 + tw + (22 if primary else 0))
        ix, iy = pad, (h - 20) / 2
        fg = t["fg"]
        lead = (f'<circle class="dot" cx="{pad + 4}" cy="{h / 2}" r="3.2" fill="{fg}"/>' if ico == "dot"
                else icon(ico, ix, iy, 20, fg, 1.8))
        tx = pad + 30
        css = ("@keyframes sw{0%{transform:translateX(-30px) skewX(-18deg)}"
               "45%,100%{transform:translateX(%dpx) skewX(-18deg)}}"
               "@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(1.8)}}"
               ".sw{animation:sw 7s ease-in-out infinite;transform-box:fill-box}"
               ".dot{animation:pulse 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
               "@media(prefers-reduced-motion:reduce){*{animation:none!important}.ov{display:none}}").replace("%d", str(w + 40))
        border = "#f2f0ea8c" if primary else "#ffffff30"
        body = (
            f'<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="6"/></clipPath></defs>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="6" fill="#151517" '
            f'fill-opacity=".85" stroke="{border}"/>'
            f'<g clip-path="url(#c)"><rect class="sw ov" x="0" y="0" width="26" height="{h}" '
            f'fill="#f2f0ea" fill-opacity=".09"/></g>'
            + lead + text("serif", label, tx, h / 2 + 5, 14, fg, track=-0.01)
            + (icon("arrow", w - pad - 12, h / 2 - 8, 16, t["muted"], 2) if primary else ""))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
                f'role="img" aria-label="{esc(label)}"><style>{css}</style>{drain_defs()}{body}</svg>')
    return build


# ---------------------------------------------------------------- about

ABOUT_INTRO = ("I'm Leonardo Vanni, a backend engineer based in Chapecó, Brazil. I build "
               "multi-tenant, data-intensive APIs, from agribusiness to finance and mental health.")
ABOUT_P = ("I enjoy complex problems and systems that have to hold up in production: lots of data, "
           "many customers on one system and infrastructure that lets you sleep at night. I care about "
           "performance, clean code and an agile team that delivers business value.")
EDU = [("UniSENAI Santa Catarina", "Technology degree in Systems Analysis and Development", "Feb 2022 — Aug 2024"),
       ("SENAI/SC", "Technical Diploma in Systems Development", "2020 — 2021")]
LANGS = [("Portuguese", "Native"), ("English", "Advanced"), ("Spanish", "Basic")]


def about(t):
    pad, top = 52, 100
    lines = open(os.path.join(ROOT, "data", "portrait.txt"), encoding="utf-8").read().split("\n")
    ramp = "@%#*+=-:. "
    lines = ["".join(ramp[len(ramp) - 1 - ramp.index(c)] if c in ramp else c for c in l) for l in lines]
    cols = max(map(len, lines))
    adv, lh, fs = 2.95, 4.9, 4.9
    pw, ph = cols * adv, len(lines) * lh
    rx0 = pad + pw + 44
    rw = W - pad - rx0

    intro = wrap("serif-i", ABOUT_INTRO, 15, rw)
    para = wrap("serif-i", ABOUT_P, 11.5, rw)
    y = top + 34
    parts = [text("display", "About me", rx0, y, 30, t["fg"], track=-0.04)]
    y += 38
    for l in intro:
        parts.append(text("serif-i", l, rx0, y, 15, t["fg"]))
        y += 22
    y += 6
    for l in para:
        parts.append(text("serif-i", l, rx0, y, 11.5, t["muted"]))
        y += 17
    y += 14
    sw_ = rw / len(STATS)
    st = []
    for i, (v, l) in enumerate(STATS):
        x = rx0 + i * sw_
        st.append((f'<line x1="{x - 8:.1f}" x2="{x - 8:.1f}" y1="{y - 6}" y2="{y + 38}" stroke="{t["line"]}"/>' if i else "")
                  + text("display", v, x, y + 20, 22, t["fg"], track=-0.03)
                  + text("mono", l.upper(), x, y + 36, 7.5, t["muted"], track=0.08))
    parts.append(f'<g class="rise" style="{delay(.6)}">{"".join(st)}</g>')
    y += 64
    parts.append(f'<line x1="{rx0}" x2="{W - pad}" y1="{y - 12}" y2="{y - 12}" stroke="{t["line"]}"/>')
    parts.append(text("mono", "EDUCATION", rx0, y + 4, 9, t["sage"], track=0.16))
    y += 24
    for school, course, period in EDU:
        parts.append(text("display", school, rx0, y, 12.5, t["fg"], track=-0.01))
        parts.append(text("mono", period.upper(), W - pad, y, 8.5, t["muted"], "end", 0.06))
        y += 16
        parts.append(text("serif-i", course, rx0, y, 11, t["muted"]))
        y += 24
    lx = rx0
    for n, lv in LANGS:
        w1 = width("display", n, 11.5, -0.01)
        parts.append(text("display", n, lx, y + 4, 11.5, t["fg"], track=-0.01)
                     + text("serif-i", lv, lx + w1 + 6, y + 4, 11.5, t["muted"]))
        lx += w1 + 6 + width("serif-i", lv, 11.5) + 22
    H = int(max(y + 44, top + ph + 78))

    art = "".join(
        f'<text class="a p" x="{pad}" y="{top + 8 + (i + 1) * lh:.1f}" textLength="{pw:.0f}" '
        f'lengthAdjust="spacing" style="{delay(i * 0.02)}">{esc(l)}</text>' for i, l in enumerate(lines))
    spec = [("ROLE", "Backend Engineer"), ("COMPANY", "Epicora Software House"), ("BASED IN", "Chapecó, SC — Brazil")]
    sy = top + ph + 34
    specs = "".join(
        text("mono", k, pad + i * (pw / 3), sy, 7.5, t["sage"], track=0.14)
        + text("display", v, pad + i * (pw / 3), sy + 15, fit("display", v, 10.5, pw / 3 - 8), t["fg"], track=-0.01)
        for i, (k, v) in enumerate(spec))
    css = ("@keyframes wipe{from{opacity:0;clip-path:inset(0 100% 0 0)}to{opacity:1;clip-path:inset(0 0 0 0)}}"
           "@keyframes rise{from{opacity:0;transform:translateY(12px)}}"
           f"@keyframes scan{{0%{{transform:translateY(-24px)}}65%,100%{{transform:translateY({ph:.0f}px)}}}}"
           ".sc{animation:scan 7s ease-in-out infinite}.p{animation:wipe .7s ease-out both}"
           ".rise{animation:rise .8s cubic-bezier(.22,1,.36,1) both}"
           ".a{font-family:ui-monospace,SFMono-Regular,Consolas,'DejaVu Sans Mono',monospace;"
           f"font-size:{fs}px;white-space:pre;font-weight:700;fill:#f2f0ea}}")
    body = (
        text("mono", "ABOUT / WHOAMI", pad, 50, 10.5, t["muted"], track=0.14)
        + text("mono", "LEONARDO VANNI BONAVIGO", W - pad, 50, 10.5, t["muted"], "end", 0.14)
        + f'<line x1="{pad}" x2="{W - pad}" y1="68" y2="68" stroke="{t["line"]}"/>'
        + card(t, pad - 14, top - 8, pw + 28, ph + 92, True)
        + art
        + f'<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{t["glow"]}" stop-opacity=".3"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="pc"><rect x="{pad}" y="{top + 8}" width="{pw:.0f}" height="{ph:.0f}"/></clipPath></defs>'
        f'<g clip-path="url(#pc)"><rect class="sc ov" x="{pad}" y="{top + 8}" width="{pw:.0f}" height="24" fill="url(#sg)"/></g>'
        + f'<line x1="{pad}" x2="{pad + pw:.0f}" y1="{sy - 18}" y2="{sy - 18}" stroke="{t["line"]}"/>'
        + specs + "".join(parts))
    return sheet(W, H, body, t, css, "About Leonardo Vanni: profile, education and languages")


# ---------------------------------------------------------------- services

SERVICES = [
    ("code", "APIs and backend systems",
     "High-throughput APIs in NestJS and TypeScript, with clear business rules, stable contracts and code the team can maintain.",
     ["NestJS", "TypeScript", "REST"]),
    ("layers", "Multi-tenant architecture",
     "Per-customer data isolation, white-label operation and data modeling built to grow without rewriting the system.",
     ["Multi-tenant", "MongoDB", "PostgreSQL"]),
    ("plug", "Integrations and AI",
     "ERPs, financial institutions, Google and Stripe kept in sync in real time, plus AI features on AWS Bedrock that understand each operation's context.",
     ["ERP", "Stripe", "AWS Bedrock"]),
    ("cloud", "Cloud and DevOps",
     "Infrastructure as code on AWS (EC2, S3, Elastic Beanstalk, SES), Docker containers, automated deploys and legacy data migrations without downtime.",
     ["AWS", "Terraform", "Docker"]),
]


def tag_row(t, tags, x, y, maxx):
    out, tx = [], x
    for tg in tags:
        tw = width("mono", tg, 9) + 16
        if tx + tw > maxx:
            break
        out.append(f'<rect x="{tx:.1f}" y="{y}" width="{tw:.1f}" height="20" rx="10" fill="none" stroke="{t["line"]}"/>'
                   + text("mono", tg, tx + 8, y + 13.5, 9, t["fg"]))
        tx += tw + 6
    return "".join(out)


def services(t):
    pad, gap, top = 52, 18, 100
    cw, ch = (W - 2 * pad - gap) / 2, 176
    H = top + 2 * ch + gap + 46
    cards = []
    for i, (ic, name, desc, tags) in enumerate(SERVICES):
        x = pad + (i % 2) * (cw + gap)
        y = top + (i // 2) * (ch + gap)
        ix = x + 22
        dl = wrap("serif-i", desc, 11.5, cw - 44)
        cards.append(
            f'<g class="c" style="{delay(0.1 + i * 0.12)}">' + card(t, x, y, cw, ch)
            + f'<rect x="{ix}" y="{y + 20}" width="38" height="38" rx="6" fill="none" stroke="{t["line"]}"/>'
            + icon(ic, ix + 10, y + 30, 18, t["fg"], 1.8)
            + text("mono", f"0{i + 1}", x + cw - 22, y + 36, 10, t["muted"], "end", 0.1)
            + text("display", name, ix + 52, y + 44, 17, t["fg"], track=-0.02)
            + "".join(text("serif-i", l, ix, y + 82 + k * 17, 11.5, t["muted"]) for k, l in enumerate(dl))
            + tag_row(t, tags, ix, y + ch - 36, x + cw - 14) + "</g>")
    css = ("@keyframes rise{from{opacity:0;transform:translateY(16px)}}"
           ".c{animation:rise .8s cubic-bezier(.22,1,.36,1) both}")
    body = (text("mono", "WHAT I DO / 04", pad, 50, 10.5, t["muted"], track=0.14)
            + text("mono", "FROM API DESIGN TO PRODUCTION DEPLOYS", W - pad, 50, 10.5, t["muted"], "end", 0.14)
            + f'<line x1="{pad}" x2="{W - pad}" y1="68" y2="68" stroke="{t["line"]}"/>' + "".join(cards))
    return sheet(W, H, body, t, css, "What I do: APIs, multi-tenant architecture, integrations and AI, cloud and DevOps")


# ---------------------------------------------------------------- experience

JOBS = [
    ("DEC 2024 — PRESENT", "Backend Engineer", "Epicora Software House", [
        "Primary backend developer on a geospatial platform with 60,000+ properties and offline-first mobile sync.",
        "Vehicle financing platform with 15,500+ financings and 70,000+ proposals.",
        "AI features on AWS Bedrock, and migrations of 38,000+ records and 1,200+ students from legacy systems.",
        "Built Watchtower, the team's internal observability platform: uptime checks, incident alerts, Sentry-compatible error tracking and a PR review queue.",
        "Scaffolding CLI, a Claude-powered code review plugin and Infisical adoption: 1,000+ secrets across about 20 projects.",
    ], ["TypeScript", "NestJS", "MongoDB", "AWS", "Docker", "Terraform"]),
    ("OCT 2022 — DEC 2024", "Full Stack Developer", "Questor Sistemas", [
        "Front-end and back-end features for web applications in C#, .NET and TypeScript.",
        "Relational modeling and queries with Entity Framework and PostgreSQL.",
        "Web scraping projects with PHP, Laravel, MongoDB and Docker.",
    ], ["C#", ".NET", "TypeScript", "PostgreSQL"]),
    ("JUN — OCT 2022", "Support Analyst", "Hub2b", [
        "L1 support for 50+ client companies, including large retail brands, on a marketplace integration platform.",
        "Custom PostgreSQL queries to investigate issues and correct client data.",
    ], ["PostgreSQL", "SQL", "Marketplace integrations"]),
]


def experience(t):
    pad, tl, cx0 = 52, 66, 100
    cw = W - pad - cx0
    y = 104
    blocks, dots = [], []
    for k, (period, role, company, hl, tags) in enumerate(JOBS):
        ytop = y
        dots.append(f'<circle cx="{tl}" cy="{y + 6}" r="4.5" fill="{t["fg"]}"/>')
        h_items = [wrap("serif-i", b, 11.5, cw - 70) for b in hl]
        ch = 26 + 20 + 26 + sum(len(w_) * 16 + 7 for w_ in h_items) + 24 + 30
        parts = [text("display", period, cx0, y + 11, 14, t["fg"], track=-0.01),
                 card(t, cx0, y + 28, cw, ch, True)]
        yy = y + 28 + 36
        parts.append(text("display", role, cx0 + 24, yy, 19, t["fg"], track=-0.02))
        parts.append(text("display", company, cx0 + 24, yy + 22, 12.5, t["deep"], track=-0.01))
        yy += 54
        for lines in h_items:
            parts.append(text("mono", "–", cx0 + 24, yy, 11, t["muted"]))
            for ln in lines:
                parts.append(text("serif-i", ln, cx0 + 44, yy, 11.5, t["fg"]))
                yy += 16
            yy += 7
        parts.append(tag_row(t, tags, cx0 + 24, yy + 2, cx0 + cw - 14))
        blocks.append(f'<g class="c" style="{delay(0.2 + k * 0.25)}">{"".join(parts)}</g>')
        y += 28 + ch + 34
    H = int(y - 8)
    css = ("@keyframes rise{from{opacity:0;transform:translateY(16px)}}"
           "@keyframes grow{from{transform:scaleY(0)}}"
           ".c{animation:rise .8s cubic-bezier(.22,1,.36,1) both}"
           ".tl{animation:grow 1.6s cubic-bezier(.65,0,.35,1) both;transform-box:fill-box;transform-origin:top}")
    body = (text("mono", "EXPERIENCE / 2022 — NOW", pad, 50, 10.5, t["muted"], track=0.14)
            + text("mono", "THREE ROLES, ONE DIRECTION", W - pad, 50, 10.5, t["muted"], "end", 0.14)
            + f'<line x1="{pad}" x2="{W - pad}" y1="68" y2="68" stroke="{t["line"]}"/>'
            + f'<rect class="tl" x="{tl - .5}" y="110" width="1" height="{H - 140}" fill="{t["fg"]}" fill-opacity=".7"/>'
            + "".join(dots) + "".join(blocks))
    return sheet(W, H, body, t, css, "Experience: Epicora Software House, Questor Sistemas and Hub2b")


# ---------------------------------------------------------------- skills

SKILLS = ["TypeScript", "NestJS", "Node.js", "MongoDB", "AWS · EC2, S3", "Elastic Beanstalk",
          "Amazon SES", "IaC · Terraform", "CI/CD · GitHub Actions", "High Throughput",
          "SQL · PostgreSQL", "Everyday AI", "DevOps", "Docker", "Cloudflare",
          "ElastiCache · Redis", "Multi-tenant", "Lightsail", "Go", "C# / .NET"]


def skills(t):
    H, pad = 252, 52

    def row(items, y, rev):
        chips, x = [], 0.0
        for s in items:
            tw = width("serif-i", s, 13)
            w = tw + 48
            chips.append(
                f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="40" rx="6" fill="#151517" fill-opacity=".85" stroke="{t["line"]}"/>'
                f'<rect x="{x + 16:.1f}" y="{y + 17}" width="6" height="6" fill="{t["deep"]}"/>'
                + text("serif-i", s, x + 32, y + 25, 13, t["fg"]))
            x += w + 10
        return "".join(chips), x

    r1, w1 = row(SKILLS[:10], 108, False)
    r2, w2 = row(SKILLS[10:], 160, True)
    dup = lambda g, w: f'<g>{g}</g><g transform="translate({w:.1f} 0)">{g}</g>'
    css = (f"@keyframes m1{{to{{transform:translateX({-w1:.1f}px)}}}}"
           f"@keyframes m2{{from{{transform:translateX({-w2:.1f}px)}}to{{transform:translateX(0)}}}}"
           ".m1{animation:m1 46s linear infinite}.m2{animation:m2 52s linear infinite}")
    body = (
        text("mono", "SKILLS / 20", pad, 50, 10.5, t["muted"], track=0.14)
        + text("mono", "WHAT I USE MOST IN PRODUCTION, IN ORDER", W - pad, 50, 10.5, t["muted"], "end", 0.14)
        + f'<line x1="{pad}" x2="{W - pad}" y1="68" y2="68" stroke="{t["line"]}"/>'
        + f'<defs><clipPath id="mc"><rect x="{pad}" y="96" width="{W - 2 * pad}" height="110"/></clipPath>'
        f'<linearGradient id="fl"><stop offset="0" stop-color="#101216"/><stop offset="1" stop-color="#101216" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="fr"><stop offset="0" stop-color="#101216" stop-opacity="0"/><stop offset="1" stop-color="#101216"/></linearGradient></defs>'
        f'<g clip-path="url(#mc)"><g class="m1" style="{delay(0)}" transform="translate({pad} 0)">{dup(r1, w1)}</g>'
        f'<g class="m2" style="{delay(0)}" transform="translate({pad} 0)">{dup(r2, w2)}</g></g>'
        f'<rect x="{pad}" y="96" width="70" height="110" fill="url(#fl)"/>'
        f'<rect x="{W - pad - 70}" y="96" width="70" height="110" fill="url(#fr)"/>'
        + text("mono", "TYPESCRIPT-FIRST  ·  AWS IN PRODUCTION  ·  AI IN THE DAILY LOOP", pad, H - 24, 9, t["muted"], track=0.14))
    return sheet(W, H, body, t, css, "Skills: TypeScript, NestJS, Node.js, MongoDB, AWS, Terraform, Docker and more")


# ---------------------------------------------------------------- work

CASES = [
    ("01", "60k+", "PROPERTIES", "Territorial Intelligence",
     "Vector-tile map and voice-and-AI field capture for agribusiness.",
     ["NestJS", "Geospatial", "AI"], "Built for millions · 5 access roles"),
    ("02", "1.5k+", "USERS", "Sports Coaching SaaS",
     "White-label tenants with strict data isolation and a contextual AI chat.",
     ["NestJS", "Multi-tenant", "Stripe"], "45k+ workouts · 24k+ diet records"),
    ("03", "70k+", "PROPOSALS", "Vehicle Financing",
     "Real-time ERP and inventory sync, validated across financial institutions.",
     ["NestJS", "ERP", "MongoDB"], "15.5k+ financings · 13.5k+ clients"),
    ("04", "20 GB", "UPLOADS", "Video & Marketing",
     "Multipart uploads straight to S3, AI agents, Stripe subscriptions and two-way Google Calendar sync.",
     ["NestJS", "S3", "Stripe", "Google API"], "100+ large files, in real time"),
    ("05", "9", "AI AGENTS", "Cosmos · Personal project",
     "A personal assistant with specialist agents and local voice, documented in 51 decisions.",
     ["NestJS", "AI agents", "Voice"], "51 ADRs · 265 test files · ~60k lines of TypeScript"),
]


def work(t):
    pad, gap, top = 52, 18, 100
    c3 = (W - 2 * pad - 2 * gap) / 3
    c2 = (W - 2 * pad - gap) / 2
    ch = 274
    H = top + 2 * ch + gap + 46
    cards = []
    for i, (idx, big, unit, title, desc, tags, foot) in enumerate(CASES):
        if i < 3:
            x, y, cw = pad + i * (c3 + gap), top, c3
        else:
            x, y, cw = pad + (i - 3) * (c2 + gap), top + ch + gap, c2
        ix = x + 22
        dl = wrap("serif-i", desc, 11.5, cw - 44)
        cards.append(
            f'<g class="c" style="{delay(0.1 + i * 0.12)}">' + card(t, x, y, cw, ch)
            + text("mono", f"({idx})", ix, y + 32, 10, t["sage"], track=0.1)
            + text("display", big, ix, y + 88, 46, t["fg"], track=-0.04)
            + text("mono", unit, ix, y + 110, 9.5, t["deep"], track=0.16)
            + f'<line x1="{ix}" x2="{x + cw - 22:.1f}" y1="{y + 126}" y2="{y + 126}" stroke="{t["line"]}"/>'
            + text("display", title, ix, y + 152, fit("display", title, 14.5, cw - 44), t["fg"], track=-0.02)
            + "".join(text("serif-i", l, ix, y + 172 + k * 16, 11, t["muted"]) for k, l in enumerate(dl))
            + tag_row(t, tags, ix, y + ch - 52, x + cw - 14)
            + text("mono", foot.upper(), ix, y + ch - 16, fit("mono", foot.upper(), 8, cw - 44), t["muted"], track=0.04)
            + "</g>")
    css = ("@keyframes rise{from{opacity:0;transform:translateY(16px)}}"
           ".c{animation:rise .8s cubic-bezier(.22,1,.36,1) both}")
    body = (text("mono", "PROJECTS / 05", pad, 50, 10.5, t["muted"], track=0.14)
            + text("mono", "PRODUCTION SYSTEMS + ONE PERSONAL BUILD", W - pad, 50, 10.5, t["muted"], "end", 0.14)
            + f'<line x1="{pad}" x2="{W - pad}" y1="68" y2="68" stroke="{t["line"]}"/>' + "".join(cards))
    return sheet(W, H, body, t, css, "Projects: territorial intelligence, sports SaaS, vehicle financing, video platform and Cosmos")


# ---------------------------------------------------------------- contact

def contact(t):
    H, pad = 240, 52
    field, fcss = ascii_field(t, 0, 0, W, H, seed=5.1, strength=.26, left_fade=.2, tag="b")
    css = fcss + ("@keyframes rise{from{opacity:0;transform:translateY(14px)}}"
                  "@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(1.8)}}"
                  ".rise{animation:rise .9s cubic-bezier(.22,1,.36,1) both}"
                  ".dot{animation:pulse 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}")
    body = (field
            + text("mono", "CONTACT / GET IN TOUCH", pad, 50, 10.5, t["muted"], track=0.14)
            + f'<circle class="dot" cx="{W - pad - width("mono", "REPLIES AS SOON AS I CAN", 10.5, 0.14) - 14:.1f}" cy="46.5" r="3.4" fill="{t["deep"]}"/>'
            + text("mono", "REPLIES AS SOON AS I CAN", W - pad, 50, 10.5, t["muted"], "end", 0.14)
            + f'<line x1="{pad}" x2="{W - pad}" y1="68" y2="68" stroke="{t["line"]}"/>'
            + f'<g class="rise" style="{delay(0.1)}">'
            + text("display", "Let's build something.", pad, 134, 40, t["fg"], track=-0.04) + "</g>"
            + f'<g class="rise" style="{delay(0.3)}">'
            + text("serif-i", "Tell me about your project and I'll reply as soon as I can.", pad, 166, 14, t["muted"]) + "</g>"
            + f'<g class="rise" style="{delay(0.5)}">'
            + icon("mail", pad, 188, 18, t["deep"], 1.8)
            + text("mono-b", "leonardovanni21@gmail.com", pad + 28, 202, 13, t["fg"], track=0.02) + "</g>")
    return sheet(W, H, body, t, css, "Contact: leonardovanni21@gmail.com")


def build_all():
    write_all("hero", hero)
    for name, label, ico, primary in BUTTONS:
        write_all(f"btn-{name}", button(label, ico, primary))
    write_all("about", about)
    write_all("services", services)
    write_all("experience", experience)
    write_all("skills", skills)
    write_all("work", work)
    write_all("contact", contact)
