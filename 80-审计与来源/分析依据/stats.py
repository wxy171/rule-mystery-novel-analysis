# -*- coding: utf-8 -*-
import re, statistics, collections
src = "规则怪谈：我能完美利用规则.txt"
txt = open(src, encoding="utf-8", errors="replace").read()
lines = [l.strip().lstrip("\ufeff") for l in txt.split("\n")]
lines = [l for l in lines if l]
# strip leading full-width spaces
paras = [l.strip() for l in lines]
body = [p for p in paras if p and not p.startswith("第") ]
# chapter ranges by line index
hdr = re.compile(r"^第(\d+)章")
segs = collections.defaultdict(list)
cur = 0
for p in paras:
    m = hdr.match(p)
    if m:
        cur = int(m.group(1)); continue
    if cur: segs[cur].append(p)

def stats(ps):
    n = len(ps)
    if not n: return None
    lens = [len(p) for p in ps]
    dia = sum(1 for p in ps if p.startswith("“") or p.startswith("「"))
    par = sum(1 for p in ps if p.startswith("（"))
    nar = n - dia - par
    sents = []
    for p in ps:
        for s in re.split(r"[。！？…]+", p):
            s = s.strip()
            if s: sents.append(len(s))
    return dict(n=n, avg=round(statistics.mean(lens),1), med=statistics.median(lens),
                p90=sorted(lens)[int(n*0.9)], dia=round(dia/n*100,1), par=round(par/n*100,1),
                nar=round(nar/n*100,1), sent_avg=round(statistics.mean(sents),1) if sents else 0,
                le20=round(sum(1 for x in lens if x<=20)/n*100,1),
                ge60=round(sum(1 for x in lens if x>=60)/n*100,1))

bands = [(1,20),(21,54),(55,77),(78,170),(171,268),(269,340),(341,397),(398,481),(482,520)]
for a,b in bands:
    ps = [p for c in range(a,b+1) for p in segs.get(c,[])]
    s = stats(ps)
    print(a,b,s)
print("TOTAL", stats([p for c in segs for p in segs[c]]))
# top opening words of paragraphs
print("ch520 lines", len(segs.get(520,[])))
