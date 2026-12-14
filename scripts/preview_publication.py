"""Build the unaccepted opening chapter preview with the existing Option D template.
Never use this route for public publication; it does not assert reader acceptance.
"""
import argparse
from pathlib import Path
import re
from html import escape
import shutil
import markdown
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "experiments/publication-intent/chapter-01"
W,H = 1122,1402
INK="#304538"; BRASS="#a9793e"; CREAM="#f8edda"; DARK="#223d35"
FONT=Path("/usr/share/fonts/truetype/dejavu")
def font(n,b=False):
    return ImageFont.truetype(str(FONT/("DejaVuSerif-Bold.ttf" if b else "DejaVuSerif.ttf")),n)
def art(im,name,box):
    p=ROOT/"design"/(name+".png")
    with Image.open(p) as src:
        a=src.convert("RGBA"); a=a.crop(a.getbbox()); a.thumbnail((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS)
        im.alpha_composite(a,(box[0]+(box[2]-box[0]-a.width)//2,box[1]+(box[3]-box[1]-a.height)//2))
def center(d,x,y,s,n=28,b=False,color=INK):
    d.text((x,y),s,font=font(n,b),fill=color,anchor="mt")
def lines(d,x,y,ss,n=25,space=36):
    for i,s in enumerate(ss): center(d,x,y+i*space,s,n)
def frame(title,sub):
    im=Image.new("RGBA",(W,H),CREAM); d=ImageDraw.Draw(im)
    d.rounded_rectangle((23,23,W-23,H-23),radius=30,outline=BRASS,width=3)
    d.rounded_rectangle((34,34,W-34,H-34),radius=24,outline="#dcc49b",width=2)
    center(d,W//2,57,title,46,True); center(d,W//2,122,sub,26)
    d.line((65,173,W-65,173),fill=BRASS,width=2)
    return im,d
def panel(d,box,fill="#fff7e7"):
    d.rounded_rectangle(box, radius=20, fill=fill, outline="#c8ad82",width=2)
def arrow(d,points):
    d.line(points,fill="#55755e",width=6,joint="curve")
    import math
    x,y=points[-1]; xx,yy=points[-2]; a=math.atan2(y-yy,x-xx)
    d.polygon([(x,y),(x-19*math.cos(a-.52),y-19*math.sin(a-.52)),(x-19*math.cos(a+.52),y-19*math.sin(a+.52))],fill="#55755e")
def save(im,path):
    im.convert("RGB").save(path,optimize=True)
def plates():
    im,d=frame("A machine that predicts","What changes at inference, and what stays fixed")
    panel(d,(66,205,520,473)); panel(d,(602,205,1056,473))
    art(im,"objects/desk",(95,215,490,380)); art(im,"objects/model",(705,216,952,380))
    center(d,293,380,"Current context",31,True); lines(d,293,423,["Input + generated tokens"],23)
    center(d,829,380,"Trained model",31,True); lines(d,829,423,["Weights fixed at inference"],23)
    arrow(d,[(293,473),(293,503),(561,503),(561,540)]);arrow(d,[(829,473),(829,503),(561,503)])
    panel(d,(161,540,961,797))
    center(d,561,565,"Transformer computation",32,True)
    lines(d,561,616,["Token representations → learned layers","Attention incorporates information","from allowed positions."],25,37)
    center(d,561,738,"Vocabulary scores (logits)",30,True)
    arrow(d,[(561,797),(561,838)])
    panel(d,(161,838,961,1110))
    center(d,561,860,"Next-token distribution",32,True)
    for i,(label,val) in enumerate([("A",.50),("B",.30),("C",.20)]):
        y=920+i*48; d.text((235,y),label,font=font(25,True),fill=INK);d.rounded_rectangle((300,y,300+int(val*720),y+29),radius=8,fill="#708c70")
    center(d,561,1072,"Illustrative probabilities; not measured",22)
    arrow(d,[(561,1110),(561,1140)])
    panel(d,(161,1140,961,1265))
    center(d,561,1157,"Decode: choose or sample",31,True)
    center(d,561,1207,"Append the selected token",25)
    arrow(d,[(161,1203),(48,1203),(48,338),(66,338)])
    center(d,561,1300,"Repeat until the generation stops.",29,True)
    save(im,CH/"generation.png")
    im,d=frame("From prediction to dependable work","The model is a component, not the entire system")
    panel(d,(70,203,1052,412)); art(im,"objects/notes",(92,220,365,379))
    d.text((397,240),"1. Supply intent and context",font=font(31,True),fill=INK)
    for i,s in enumerate(["Choose the information available","to the model on this call."]):d.text((397,299+i*39),s,font=font(25),fill=INK)
    arrow(d,[(561,412),(561,444)])
    panel(d,(70,444,1052,650)); art(im,"objects/model",(126,453,331,637))
    d.text((397,480),"2. Produce a proposal",font=font(31,True),fill=INK)
    for i,s in enumerate(["The learned model predicts an","output or a requested action."]):d.text((397,538+i*39),s,font=font(25),fill=INK)
    arrow(d,[(561,650),(561,682)])
    panel(d,(70,682,1052,890)); art(im,"objects/apron",(144,694,325,877))
    d.text((397,716),"3. Control execution",font=font(31,True),fill=INK)
    for i,s in enumerate(["Runtime permits or rejects actions;","tools return observed results."]):d.text((397,774+i*39),s,font=font(25),fill=INK)
    arrow(d,[(561,890),(561,922)])
    panel(d,(70,922,1052,1130)); art(im,"characters/operator-inspecting",(132,932,337,1117))
    d.text((397,957),"4. Check the evidence",font=font(31,True),fill=INK)
    for i,s in enumerate(["Evaluate the result against criteria.","A claim of success is not evidence."]):d.text((397,1015+i*39),s,font=font(25),fill=INK)
    arrow(d,[(561,1130),(561,1151),(312,1151),(312,1170)])
    arrow(d,[(561,1151),(810,1151),(810,1170)])
    panel(d,(92,1170,532,1280), "#e0ead9");panel(d,(590,1170,1030,1280),"#f4dfc9")
    center(d,312,1189,"Accept",31,True);center(d,312,1233,"Criteria satisfied",24)
    center(d,810,1189,"Hold or retry",31,True);center(d,810,1233,"Evidence insufficient",24)
    arrow(d,[(810,1280),(810,1300),(1070,1300),(1070,305),(1052,305)])
    center(d,561,1340,"Retry only when appropriate; not every task needs tools.",23)
    save(im,CH/"system.png")
def render(out):
    out.mkdir(parents=True,exist_ok=True)
    source=(CH/"README.md").read_text()
    source=source.replace("*Why we are writing The Way We Build.*\n\n", "", 1)
    # Draft preview uses approved source art and candidate plates, never acceptance receipts.
    def copy_image(match):
        p=(CH/match[2]).resolve()
        if not p.is_file() or ROOT not in p.parents: raise ValueError(p)
        name="plates/"+p.stem+".webp" if p.stem != "workshop" else "art/places/workshop.webp"; dest=out/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with Image.open(p) as img:
            img.thumbnail((1600,1600));img.save(dest,"WEBP",quality=93)
        return "!["+match[1]+"]("+name+")"
    source=re.sub(r"!\[([^\]]*)\]\(([^)]+)\)",copy_image,source)
    source=source.replace("](record.md)","](https://github.com/databiker/the-way-we-build/blob/publication-intent-llm-pilot/experiments/publication-intent/chapter-01/record.md)")
    article=markdown.markdown(source,extensions=["tables","fenced_code","sane_lists","toc"])
    article=article.replace('src="art/places/workshop.webp"', 'src="art/places/workshop.webp" class="workshop"')
    article=re.sub(r"(<h2[^>]*>)",r'<div class="divider" aria-hidden="true">✽</div>\1',article)
    article=re.sub(r'(<p><img [^>]+></p>\s*)<p>(?=<em>)',r'\1<p class="caption">',article)
    for name in ("places/factory","places/workshop","characters/robot"):
        dest=out/"art"/(name+".webp");dest.parent.mkdir(parents=True,exist_ok=True)
        with Image.open(ROOT/"design"/(name+".png")) as img:
            img.thumbnail((1650,1650));img.save(dest,"WEBP",quality=92)
    fields=dict(title="A machine that predicts",chapter="A machine that predicts",number="Chapter 1 · Candidate",short_title="Chapter 1",subtitle="Engineering dependable systems with probabilistic AI",article=article,help="",ending='<p class="endnote">Candidate preview · independent acceptance pending.</p>',reading="chapter",folio="",adjacent="",library="")
    template=(ROOT/"site/storybook.html").read_text()
    html=re.sub(r"{{(\w+)}}",lambda m:fields[m[1]],template)
    (out/"index.html").write_text(html)
    print("Candidate preview:",out/"index.html")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True);p.add_argument("--make-plates",action="store_true")
    a=p.parse_args()
    if a.make_plates: plates()
    render(a.out)
