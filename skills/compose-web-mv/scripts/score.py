"""Create a working example, audit its cue sheet, or build one self-contained player."""
from pathlib import Path
import argparse, base64, json, math, re, struct, wave, io
ASSETS=Path(__file__).resolve().parents[1]/"assets"
MIME={".mp3":"audio/mpeg",".wav":"audio/wav",".m4a":"audio/mp4",".ogg":"audio/ogg"}

def require(ok,msg):
    if not ok: raise ValueError(msg)

def chime():
    # A tiny original rehearsal recording. All note onsets are deterministic.
    out=io.BytesIO()
    with wave.open(out,"wb") as w:
        rate=22050
        w.setparams((1,2,rate,0,"NONE","NONE"))
        samples=bytearray()
        for i in range(rate*12):
            t=i/rate
            v=0.
            for k,f in enumerate([220,330,440,494,587,440,660,330,294,440,554,220]):
                d=t-k
                if 0<=d<3:
                    v+=sum(a*math.sin(math.tau*d*f*h) for a,h in [(1,1),(.3,2),(.13,3.01)])*min(1,90*d)*math.exp(-2.1*d)
            samples+=struct.pack("<h",int(11000*v*min(1,(12-t)*4)))
        w.writeframes(samples)
    return out.getvalue()

def init(folder):
    folder.mkdir(parents=True,exist_ok=False)
    (folder/"chime.wav").write_bytes(chime())
    for name in ("score.json","draw.js"):
        (folder/name).write_bytes((ASSETS/name).read_bytes())
    return folder

def audit(folder):
    s=json.loads((folder/"score.json").read_text(encoding="utf-8-sig"))
    def number(z):
        return type(z) in (float,int) and math.isfinite(z)
    require(isinstance(s.get("title"),str) and s["title"].strip(),"missing title")
    end=s["duration"]
    require(number(end) and end>0,"invalid duration")
    track=folder/s["audio"]
    require(track.suffix.lower() in MIME and track.is_file() and track.stat().st_size>0,"invalid audio")
    if track.suffix.lower()==".wav":
        with wave.open(str(track),"rb") as stream:
            require(abs(stream.getnframes()/stream.getframerate()-end)<.04,"duration differs from WAV")
    require(isinstance(s["shots"],list) and s["shots"],"no shots")
    seen=set()
    last=0
    for i,q in enumerate(s["shots"]):
        a,b=q["start"],q["end"]
        require(number(a) and number(b) and a==last and a<b<=end,f"shot {i+1}: gap, overlap or invalid time")
        require(isinstance(q["lyric"],str),f"shot {i+1}: invalid lyric")
        key=q["id"]
        require(isinstance(key,str) and re.fullmatch(r"[a-z][a-z0-9-]*",key) and key not in seen,f"invalid or repeated id {key}")
        seen.add(key)
        marks=q.get("marks",{})
        require(isinstance(marks,dict) and all(number(t) and a<=t<b for t in marks.values()),f"{key}: anchor outside shot")
        if b-a>s.get("warnAfter",8): print(f"Review pacing: {key} ({b-a:.2f}s)")
        last=b
    require(last==end,"incomplete timeline")
    code=(folder/"draw.js").read_text(encoding="utf-8-sig")
    require(not re.search(r"</script\b",code,re.I),"unsafe script terminator in renderer")
    require(re.search(r"\bfunction\s+draw\s*\(",code),"draw function missing")
    print(f'{len(seen)} shots | {end:g}s | {sum(len(q.get("marks",{})) for q in s["shots"])} anchors')
    return s,track,code

def build(folder,out):
    s,track,code=audit(folder)
    data={k:s[k] for k in ("title","duration","shots")}
    values={"SCORE":json.dumps(data,ensure_ascii=False,allow_nan=False).replace("<","\\u003c"),
            "DRAW":code,"AUDIO":"data:"+MIME[track.suffix.lower()]+";base64,"+base64.b64encode(track.read_bytes()).decode()}
    html=re.sub(r"@@(AUDIO|DRAW|SCORE)@@",lambda m:values[m[1]],(ASSETS/"player.html").read_text(encoding="utf8"))
    require(out.suffix.lower()==".html","choose an .html output")
    with out.open("x",encoding="utf8",newline="\n") as f: f.write(html)
    print(out)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["init","check","build"])
    p.add_argument("project",type=Path)
    p.add_argument("-o","--output",type=Path)
    a=p.parse_args()
    try:
        if a.mode=="init": init(a.project)
        if a.mode=="build": build(a.project,a.output or a.project/"index.html")
        else: audit(a.project)
    except (ValueError,KeyError,TypeError,OSError,wave.Error,EOFError) as exc:
        p.error(str(exc))
