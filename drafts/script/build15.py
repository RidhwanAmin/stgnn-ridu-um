"""Build script.txt (no cues) from script_15min_source.txt (@@ per click), timed to 15:00, and set step anchors."""
import json,re,math,sys
total=int(sys.argv[1]) if len(sys.argv)>1 else 900
old=open("script_20min.txt",encoding="utf8").read()
titles={b.split("|")[0][3:].strip():b.split("\n")[0].split("|")[1].strip() for b in re.split(r"\n(?=## )",old)}
clocks_after={b.split("|")[0][3:].strip() for b in re.split(r"\n(?=## )",old) if "CLOCK" in b}
steps=json.load(open("steps.json",encoding="utf8"))
t=open("script_15min_source.txt",encoding="utf8").read(); assert "—" not in t
data=[]
for b in re.split(r"\n(?=## )",t.strip()):
    lines=b.split("\n"); n=lines[0][3:].strip(); body=[l for l in lines[1:] if l.strip()]
    q=[l for l in body if l.startswith("?")]; sp=[l for l in body if not l.startswith("?")]
    w=len(" ".join(sp).replace("@@","").replace("[[","").replace("]]","").split()); data.append((n,sp,q,w))
tot=sum(d[3] for d in data); units=total//5
ideal=[d[3]/tot*units for d in data]; fl=[max(3,math.floor(x)) for x in ideal]
for i in sorted(range(len(ideal)),key=lambda i: ideal[i]-math.floor(ideal[i]),reverse=True)[:units-sum(fl)]: fl[i]+=1
out=[];clock=0
for (n,sp,q,w),u in zip(data,fl):
    sec=u*5; clock+=sec; L=[f"## {n} | {titles[n]} | {sec//60}:{sec%60:02d}"]
    segs=[l[2:] for l in sp if l.startswith("@@")]
    if n in steps:
        assert len(segs)==len(steps[n]),(n,len(segs),len(steps[n]))
        for seg,st in zip(segs,steps[n]): st[0]=seg[:28]; L+=[seg,""]
    else:
        for l in sp: L+=[l,""]
    L+=q
    if n in clocks_after: L.append(f"CLOCK | By here: {clock//60}:{clock%60:02d}")
    out.append("\n".join(L).rstrip("\n"))
open("script.txt","w",encoding="utf8").write("\n\n".join(out)+"\n")
json.dump(steps,open("steps.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
r=[round(d[3]/(u*5)*60) for d,u in zip(data,fl)]
print("words",tot,"| wpm",min(r),"-",max(r),"| total",clock,"|",re.findall(r"By here: (\d+:\d+)","\n".join(out)))
