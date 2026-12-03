# One-off restyle of src.html: embedded fonts + new visual layer.
import pathlib, base64, io, re
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib.instancer import instantiateVariableFont
p=pathlib.Path("src.html"); s=p.read_text()
chars=set(s)|set(map(chr,range(32,127)))|set("→←↑↓⇅·×’“”…✓●◆")
def face(path,family,weight,style="normal",wght=None):
    f=TTFont(path)
    if wght and "fvar" in f: f=instantiateVariableFont(f,{"wght":wght})
    o=subset.Options(); o.flavor="woff"; o.layout_features=["kern","liga"]
    sb=subset.Subsetter(o); sb.populate(text="".join(chars)); sb.subset(f)
    f.flavor="woff"; b=io.BytesIO(); f.save(b)
    return f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};font-display:swap;src:url(data:font/woff;base64,{base64.b64encode(b.getvalue()).decode()}) format('woff')}}"
G="/usr/share/fonts/truetype/google-fonts/"; I="/usr/share/fonts/opentype/inter/"
fonts="".join([
 face(G+"Lora-Variable.ttf","TxSerif",600,wght=600),
 face(G+"Lora-Italic-Variable.ttf","TxSerif",500,"italic",wght=500),
 face(I+"Inter-Regular.otf","TxSans",400),
 face(I+"Inter-SemiBold.otf","TxSans",600),
 face(I+"Inter-Bold.otf","TxSans",700)])
css=fonts+"""
body{font-family:TxSans,system-ui,sans-serif;line-height:1.65;background:radial-gradient(900px 420px at 90% -40px,color-mix(in srgb,var(--eth) 17%,transparent),transparent 70%),radial-gradient(700px 420px at -10% 120px,color-mix(in srgb,var(--btc) 17%,transparent),transparent 70%),var(--bg)}
h1,h2{font-family:TxSerif,Georgia,serif;font-weight:600}
h1{font-size:clamp(2.5rem,9vw,4.6rem);letter-spacing:-.025em;margin:.45em 0 .35em}
h1 em{font-style:italic;font-weight:500;background:linear-gradient(95deg,var(--btc),var(--tac) 55%,var(--eth));-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.08em}
h2{font-size:clamp(1.8rem,5.5vw,2.5rem);margin-bottom:.6em}
h3{font-weight:700;letter-spacing:-.01em}
header{padding-top:52px;padding-bottom:30px}
header .tag{display:inline-block;padding:8px 13px;border:1px solid var(--line);border-radius:99px;background:var(--card)}
.tag{font-family:ui-monospace,Menlo,monospace}
.note{margin-top:26px;max-width:440px;border-radius:20px;padding:20px;background:linear-gradient(145deg,#1d1b26,#101015);color:#f3f1f8;box-shadow:0 22px 50px -22px rgba(30,20,60,.55);border:1px solid #34313f}
.note small{font:600 .7rem ui-monospace,Menlo,monospace;letter-spacing:.14em;text-transform:uppercase;color:#a9a5b8}
.row{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 0;border-bottom:1px dashed #3a3746;font-size:.92rem}
.row:last-child{border:0;padding-bottom:0}
.bar{width:120px;height:18px;border-radius:5px;background:repeating-linear-gradient(115deg,#53d3bb 0 7px,#2b8f80 7px 14px)}
.chip{font:600 .72rem TxSans,sans-serif;padding:4px 10px;border-radius:99px;background:#3a2a16;color:#ffbd73;white-space:nowrap}
.chip.h{background:#123a33;color:#6fe3cc}
nav{background:color-mix(in srgb,var(--bg) 84%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
nav div{gap:8px;scrollbar-width:none}
nav a{padding:6px 13px;border:1px solid var(--line);border-radius:99px;background:var(--card);font-weight:600;font-size:.82rem}
main{counter-reset:sec}
section{counter-increment:sec;padding:54px 0;border-top:0}
section+section{border-top:1px solid var(--line)}
section>h2::before{content:"0" counter(sec);display:block;font:600 .75rem ui-monospace,Menlo,monospace;letter-spacing:.2em;color:var(--tac);margin-bottom:10px}
.card,details{border-radius:18px;box-shadow:0 14px 34px -26px rgba(20,12,45,.45)}
.card{padding:20px}
details{padding:16px 18px;margin:10px 0}
summary{font-weight:700}
.b{border-top-width:1px;background:linear-gradient(165deg,color-mix(in srgb,var(--btc) 13%,var(--card)),var(--card) 62%);border-color:color-mix(in srgb,var(--btc) 45%,var(--line))}
.e{border-top-width:1px;background:linear-gradient(165deg,color-mix(in srgb,var(--eth) 13%,var(--card)),var(--card) 62%);border-color:color-mix(in srgb,var(--eth) 45%,var(--line))}
.t{border-top-width:1px;background:linear-gradient(165deg,color-mix(in srgb,var(--tac) 13%,var(--card)),var(--card) 62%);border-color:color-mix(in srgb,var(--tac) 45%,var(--line))}
#map .card h3{font:600 1.35rem TxSerif,serif}
.arrow{position:relative;padding:34px 8px 14px}
.arrow::before{content:"";position:absolute;top:4px;left:50%;height:24px;border-left:2px dashed currentColor}
.eq{font-size:clamp(1.3rem,6vw,2rem);padding:26px 12px;background:linear-gradient(145deg,#1d1b26,#101015);color:#6fe3cc;border-color:#34313f}
.hid,.pub{border-radius:13px;padding:13px 15px;border-left:3px solid var(--zk)}
.pub{border-left-color:var(--btc)}
.hid>b:first-child::before{content:"● ";color:var(--zk)}.pub>b:first-child::before{content:"◆ ";color:var(--btc)}
.steps button{font-family:TxSans,sans-serif}
.steps button[aria-pressed=true]{background:linear-gradient(95deg,#8a2a6b,#4b4fd1);border-color:transparent;color:#fff}
.btn{border-radius:99px;padding:11px 18px}
.addr li{border:1px solid var(--line);background:var(--card);border-radius:14px;padding:12px 14px;margin:8px 0;font-weight:600}
.addr code{font-weight:400;margin-top:3px}
footer{padding-top:38px}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""
s=s.replace("</style>",css+"</style>",1)
old="<h1>Tacit: tokens with hidden amounts, rooted on Bitcoin.</h1>"; assert old in s
s=s.replace(old,"<h1>Tacit: tokens with <em>hidden amounts</em>, rooted on Bitcoin.</h1>")
note='''<div class="note" aria-label="Illustration of a Tacit transfer on Bitcoin"><small>Illustration · a transfer on Bitcoin</small>
<div class="row"><span>Amount</span><span class="bar" role="img" aria-label="hidden"></span><span class="chip h">Hidden</span></div>
<div class="row"><span>Addresses</span><span class="chip">Public</span></div>
<div class="row"><span>Asset ID</span><span class="chip">Public</span></div>
<div class="row"><span>Transaction links</span><span class="chip">Public</span></div></div>
</header>'''
s=s.replace("</header>",note,1)
p.write_text(s)
