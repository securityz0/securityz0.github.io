#!/usr/bin/env python3
"""Regenerate the 'Related cases' + previous/next block on every case page.
Run from the repo root:  python3 tools/related.py
Relatedness = number of shared parent ATT&CK techniques (class="mitre-chip" tags).
Raise MIN_SHARED as the number of cases grows (2 now, 3 later)."""
import re, glob, html

MIN_SHARED = 2   # <-- change this
MAX_RELATED = 3

# case number -> short title. Add a line for every new case.
TITLES = {
"011":"AWS PerSEStence: Compromised IAM User, SES Abuse and Admin Backdoor",
"010":"Fodhelper UAC Bypass: From Phishing Link to Rogue Admin Account",
"009":"Qakbot Phishing: Macro Execution and Host Reconnaissance",
"008":"Orbit Breach: Satellite Ground Station Compromise",
"007":"TabFlow Pro Malicious Extension",
"006":"Windows Memory Forensics",
"005":"Apache Tomcat Serialized Payload RCE",
"004":"USB Forensics",
"003":"Golden Ticket",
"002":"Masqueraded Executable Intrusion",
"001":"Windows Endpoint Compromise Forensics",
}

files = {re.search(r'case-(\d+)', f).group(1): f for f in sorted(glob.glob('writeups/case-*.html'))}
tech = {n: set(re.findall(r'class="mitre-chip">(T\d{4})', open(f, encoding='utf-8').read())) for n, f in files.items()}
ns = sorted(files)
name = lambda n: files[n].split('/')[-1]

for n, f in files.items():
    s = open(f, encoding='utf-8').read()
    sc = []
    for m in ns:
        if m == n: continue
        sh = sorted(tech[n] & tech[m])
        if len(sh) >= MIN_SHARED:
            sc.append((len(sh), -abs(int(m) - int(n)), m, sh))
    sc.sort(reverse=True)
    rel = ''.join(
        f'<a href="{name(m)}"><span class="n">{m}</span><span class="t">{html.escape(TITLES[m])}</span><span class="s">{", ".join(sh)}</span></a>'
        for _, _, m, sh in sc[:MAX_RELATED])
    i = ns.index(n)
    pv = f'<a class="prev" href="{name(ns[i-1])}"><small>&larr; previous &middot; {ns[i-1]}</small>{html.escape(TITLES[ns[i-1]])}</a>' if i > 0 else ''
    nx = f'<a class="next" href="{name(ns[i+1])}"><small>next &middot; {ns[i+1]} &rarr;</small>{html.escape(TITLES[ns[i+1]])}</a>' if i < len(ns) - 1 else ''
    relblock = f'    <h2>Related cases</h2>\n    <div class="rel">{rel}</div>\n' if rel else ''
    block = f'  <div class="more">\n{relblock}    <div class="pn">{pv}{nx}</div>\n  </div>\n'
    s = re.sub(r'  <div class="more">.*?\n  </div>\n(?=\n  <footer>)', lambda _: block, s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)
    print(n, 'related:', [m for _, _, m, _ in sc[:MAX_RELATED]])
