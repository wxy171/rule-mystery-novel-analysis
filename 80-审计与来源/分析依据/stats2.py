# -*- coding: utf-8 -*-
import re, statistics
src = "规则怪谈：我能完美利用规则.txt"
txt = open(src, encoding="utf-8", errors="replace").read()
paras = [l.strip().lstrip("\ufeff").strip() for l in txt.split("\n")]
paras = [p for p in paras if p]
hdr = re.compile(r"^第(\d+)章")
segs = {}
cur = 0
for p in paras:
    m = hdr.match(p)
    if m:
        cur = int(m.group(1)); segs[cur] = []
    elif cur:
        segs[cur].append(p)
S, E = 171, 310
ps = [p for n in range(S, E+1) for p in segs.get(n, [])]

def kind(p):
    if p.startswith("（"): return "推演"
    if p.startswith("“") or p.startswith("「"): return "对话"
    if re.match(r"^[0-9]+[、.．]", p): return "列表"
    return "叙述"

dia = sum(1 for p in ps if kind(p)=="对话")
sim = sum(1 for p in ps if kind(p)=="推演")
lst = sum(1 for p in ps if kind(p)=="列表")
print("paras", len(ps), "对话%", round(dia/len(ps)*100,1), "推演%", round(sim/len(ps)*100,1), "列表%", round(lst/len(ps)*100,1))
lens=[len(p) for p in ps]
print("avg", round(statistics.mean(lens),1), "med", statistics.median(lens), "p90", sorted(lens)[int(len(lens)*.9)], "<=20%", round(sum(1 for x in lens if x<=20)/len(lens)*100,1), ">=60%", round(sum(1 for x in lens if x>=60)/len(lens)*100,1))
sents=[]
for p in ps:
    for s in re.split(r"[。！？…]+", p):
        s=s.strip()
        if s: sents.append(len(s))
print("sent_avg", round(statistics.mean(sents),1))
oc={}; cc={}
for n in range(S,E+1):
    q=segs.get(n,[])
    if len(q)<5: continue
    oc[kind(q[0])]=oc.get(kind(q[0]),0)+1
    cc[kind(q[-1])]=cc.get(kind(q[-1]),0)+1
print("open", oc); print("close", cc)
q=sum(1 for n in range(S,E+1) if segs.get(n) and segs[n][-1].endswith(("？","?")))
print("close-question", q)
lc=[sum(len(p) for p in segs.get(n,[])) for n in range(S,E+1) if segs.get(n)]
print("chapter chars med", statistics.median(lc), "mean", round(statistics.mean(lc)))
for kw in ["现实世界","直播间","弹幕","攻略组","推演","【","——"]:
    print(kw, sum(1 for p in ps if kw in p))
print("close samples")
for n in [175,185,195,205,215,225,235,245,255,265,275,285,295,305]:
    q=segs.get(n,[])
    if q: print(n, "|", q[-1][:60])
