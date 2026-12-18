#!/usr/bin/env python3
"""Regenerate llms.txt from index.html (case rows) and each case page's meta description.
Run from the repo root:  python3 tools/llms.py"""
import re, html

SITE = "https://securityz0.com"
idx = open('index.html', encoding='utf-8').read()

rows = re.findall(r'<a class="case-row" href="([^"]+)".*?<span class="n">(\d+)</span>\s*<span class="t">(.*?)</span>\s*<span class="m">(.*?)</span>\s*<span class="go">', idx, flags=re.S)
lines = []
for href, n, title, tags in rows:
    tg = [html.unescape(t) for t in re.findall(r'<span class="tag[^"]*">(.*?)</span>', tags)]
    page = open(href, encoding='utf-8').read()
    m = re.search(r'<meta name="description" content="(.*?)"', page)
    desc = html.unescape(m.group(1)).strip() if m else ''
    meta = ' · '.join(tg)
    lines.append(f"- [{html.unescape(title)} (Case {n})]({SITE}/{href}): {desc} [{meta}]")

out = f"""# Alisson (securityz0)

> Blue Team and DFIR portfolio. Each case is a written investigation of a LetsDefend alert or challenge, with the evidence collected, a timeline, findings and the attack chain mapped to MITRE ATT&CK.

The author is a Blue Team analyst candidate focused on digital forensics, incident response, threat hunting and security operations. Every case page lists its evidence and ATT&CK techniques. Cases are numbered, with higher numbers being newer. The home page also has a technique map showing which ATT&CK techniques each case observed.

## Investigations

{chr(10).join(lines)}

## Site

- [Home]({SITE}/): Portfolio overview, case list with search and filters, and the ATT&CK technique map
- [Sitemap]({SITE}/sitemap.xml): All pages
- [RSS feed]({SITE}/feed.xml): Case write-ups, newest first

## Profiles

- [GitHub](https://github.com/securityz0)
- [LinkedIn](https://www.linkedin.com/in/alisson-port0/)
- [LetsDefend](https://app.letsdefend.io/user/securityx0)
"""
open('llms.txt', 'w', encoding='utf-8').write(out)
print(len(rows), 'cases')
