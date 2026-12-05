import os, re, sys
ROOT = r"D:\deepseek\rule-mystery-novel-analysis"
bad = []
files = []
for d, dirs, fs in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in ('.git', '.analysis')]
    for f in fs:
        if f.endswith('.md'):
            files.append(os.path.join(d, f))
link_re = re.compile(r'\]\(([^)\s]+)\)')
for p in files:
    try:
        txt = open(p, encoding='utf-8').read()
    except Exception as e:
        bad.append(f"{p}: READ-FAIL {e}")
        continue
    for m in link_re.finditer(txt):
        t = m.group(1)
        if t.startswith(('http', '#')):
            continue
        anchor = ''
        if '#' in t:
            t, anchor = t.split('#', 1)
        if not t:
            continue
        tgt = os.path.normpath(os.path.join(os.path.dirname(p), t))
        if not os.path.exists(tgt):
            bad.append(f"MISSING {os.path.relpath(p, ROOT)} -> {m.group(1)}")
        elif anchor:
            body = open(tgt, encoding='utf-8').read()
            heads = [re.sub(r'\s+', '', h) for h in re.findall(r'^#+ (.+)$', body, re.M)]
            if re.sub(r'\s+', '', anchor) not in heads:
                bad.append(f"ANCHOR {os.path.relpath(p, ROOT)} -> {m.group(1)}")
print(f"files={len(files)}")
for b in bad:
    print(b)
print("OK" if not bad else f"PROBLEMS={len(bad)}")
