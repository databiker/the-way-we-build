"""Render the opening publication with Option D; public rendering requires bound acceptance."""
import argparse
import hashlib
import json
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
    center(d,293,380,"Current context",31,True); lines(d,293,418,["The | sky | is", "Illustrative token split"],22,28)
    center(d,829,380,"Trained weights",31,True); lines(d,829,423,["Weights fixed at inference"],23)
    arrow(d,[(293,473),(293,540)]);arrow(d,[(829,473),(829,540)])
    panel(d,(161,540,961,797))
    center(d,561,565,"Transformer computation",32,True)
    lines(d,561,616,["Token representations → learned layers","Each position can attend to earlier","positions and its own position."],25,37)
    center(d,561,738,"Vocabulary scores (logits)",30,True)
    arrow(d,[(561,797),(561,838)]); d.text((590,804),"Softmax: normalize scores",font=font(18),fill=INK)
    panel(d,(161,838,961,1110))
    center(d,561,860,"Next-token distribution",32,True)
    for i,(label,val) in enumerate([(" blue",.50),(" gray",.30),(" clear",.20)]):
        y=920+i*48; d.text((190,y),repr(label),font=font(25,True),fill=INK);d.rounded_rectangle((335,y,335+int(val*640),y+29),radius=8,fill="#708c70");d.text((675,y),f"{val:.0%}",font=font(23),fill=INK)
    center(d,561,1072,"Toy vocabulary and probabilities; not measured",22)
    arrow(d,[(561,1110),(561,1140)])
    panel(d,(161,1140,961,1265))
    center(d,561,1157,"Decode: choose or sample",31,True)
    center(d,561,1207,"Append: The | sky | is | blue",25)
    arrow(d,[(161,1203),(48,1203),(48,338),(66,338)])
    center(d,561,1300,"Repeat until an end token or runtime stop.",29,True)
    save(im,CH/"generation.png")
    im,d=frame("From prediction to dependable work","The model is a component, not the entire system")
    panel(d,(70,203,1052,412)); art(im,"objects/notes",(92,220,365,379))
    d.text((397,240),"1. Supply intent and context",font=font(31,True),fill=INK)
    for i,s in enumerate(["Choose the information available","to the model on this call."]):d.text((397,299+i*39),s,font=font(25),fill=INK)
    arrow(d,[(561,412),(561,444)])
    panel(d,(70,444,1052,650)); art(im,"objects/model",(126,453,331,637))
    d.text((397,480),"2. Produce a proposal",font=font(31,True),fill=INK)
    for i,s in enumerate(["The model generates an output","or a requested action.","Direct answer → check evidence"]):d.text((397,530+i*33),s,font=font(23),fill=INK)
    arrow(d,[(561,650),(561,682)]); d.text((585,650),"Tool request",font=font(19),fill=INK)
    arrow(d,[(70,548),(49,548),(49,1020),(70,1020)])
    panel(d,(70,682,1052,890)); art(im,"objects/apron",(144,694,325,877))
    d.text((397,716),"3. Control tool execution",font=font(31,True),fill=INK)
    for i,s in enumerate(["Check permission before acting.","Allowed → tool → observed result","Denied → record denial; no action"]):d.text((397,766+i*34),s,font=font(23),fill=INK)
    arrow(d,[(561,890),(561,922)])
    panel(d,(70,922,1052,1130)); art(im,"characters/operator-inspecting",(132,932,337,1117))
    d.text((397,957),"4. Check the evidence",font=font(31,True),fill=INK)
    for i,s in enumerate(["Check answer, result or denial.","Code, model or person vs criteria."]):d.text((397,1015+i*39),s,font=font(25),fill=INK)
    arrow(d,[(561,1130),(561,1151),(231,1151),(231,1170)])
    arrow(d,[(561,1151),(561,1170)])
    arrow(d,[(561,1151),(891,1151),(891,1170)])
    panel(d,(70,1170,392,1280), "#e0ead9");panel(d,(400,1170,722,1280),"#f4dfc9");panel(d,(730,1170,1052,1280),"#f4dfc9")
    center(d,231,1189,"Accept",29,True);center(d,231,1233,"Criteria met",22)
    center(d,561,1189,"Hold",29,True);center(d,561,1233,"Fail or unsure; stop",20)
    center(d,891,1189,"Retry",29,True);center(d,891,1233,"Fail or unsure; retry safely",19)
    arrow(d,[(891,1280),(891,1300),(1070,1300),(1070,305),(1052,305)])
    center(d,561,1330,"Hold or escalate when unresolved; retry with new evidence.",21)
    save(im,CH/"system.png")
def verify_publication():
    receipt=json.loads((CH/"acceptance.json").read_text())
    if receipt.get("schema") != 1 or receipt.get("disposition") != "ACCEPT":
        raise ValueError("Publication is not accepted")
    expected={"technical":"ACCEPT","editorial":"ACCEPT","visual":"ACCEPT","reader_passed":4,"reader_total":4}
    if receipt.get("checks") != expected:
        raise ValueError("Publication acceptance checks incomplete")
    required={str(p.relative_to(ROOT)) for p in (CH/"README.md", CH/"generation.png", CH/"system.png", ROOT/"design/places/workshop.png")}
    if set(receipt.get("artifacts",{})) != required:
        raise ValueError("Publication acceptance artifact set differs")
    evidence=receipt.get("evidence",{})
    if len(evidence)!=18:
        raise ValueError("Publication acceptance evidence missing")
    for name,digest in (receipt["artifacts"] | evidence).items():
        path=(ROOT/name).resolve()
        if ROOT not in path.parents or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError("Stale publication acceptance: "+name)

def decorate_reading_pages(article, out):
    """One reading page shell; per-heading art and takeaways are editorial data."""
    meta=json.loads((CH/"page-design.json").read_text())
    if hashlib.sha256((CH/"README.md").read_bytes()).hexdigest()!=meta.get("source_sha256"):
        raise ValueError("Page takeaways require review against the current chapter")
    pages=meta["pages"]
    pattern=r'(<h([123]) id="([^"]+)">.*?</h[123]>)'
    parts=re.split(pattern,article,flags=re.S)
    ids=parts[3::4]
    if len(ids)!=len(set(ids)) or set(ids)!=set(pages):
        raise ValueError("Each reading page needs exactly one design entry")
    def export_asset(name):
        if not re.fullmatch(r'(objects|characters|places|backgrounds)/[a-z0-9-]+',name):
            raise ValueError("Invalid reading artwork: "+name)
        src=ROOT/"design"/(name+".png")
        dest=out/"art"/"reading"/(name+".webp")
        if not dest.exists():
            dest.parent.mkdir(parents=True,exist_ok=True)
            with Image.open(src) as im:
                im=im.convert("RGBA") if im.mode=="RGBA" else im.convert("RGB")
                if im.mode=="RGBA":
                    im=im.crop(im.getbbox())
                im.thumbnail((1280,800))
                im.save(dest,"WEBP",quality=91)
        return dest.relative_to(out).as_posix()
    bg=export_asset("backgrounds/background-refined")
    owl=export_asset("characters/owl-shelf-curious")
    scroll=export_asset("objects/takeaway-scroll")
    result=[parts[0]]
    for i in range(1,len(parts),4):
        heading,level,id,body=parts[i:i+4]
        item=pages[id]; art=item["art"]; takeaway=item["takeaway"].strip()
        if not 1<=len(art)<=2 or not takeaway or len(takeaway)>250:
            raise ValueError("Invalid page art or takeaway: "+id)
        # The opening's original workshop picture becomes its header, not a duplicate.
        if id==ids[0]:
            body,n=re.subn(r'<p><img [^>]*src="art/places/workshop.webp"[^>]*/?></p>',"",body,count=1)
            if n!=1:
                raise ValueError("Missing original opening artwork")
        imgs=[]
        for name in art:
            src=export_asset(name)
            cls="scene-art" if name.startswith("places/") else "object-art"
            alt="The workshop, with a worker, tools, instructions and an inspection press." if id==ids[0] and name=="places/workshop" else ""
            imgs.append(f'<img class="{cls}" src="{src}" alt="{escape(alt,quote=True)}" loading="lazy">')
        figure=f'<figure class="reading-illustration" style="--reading-paper:url({bg})">{"".join(imgs)}</figure>'
        closing=f'<aside class="page-takeaway" aria-label="Takeaway"><img class="takeaway-owl" src="{owl}" alt="" loading="lazy"><div class="takeaway-copy"><div class="takeaway-label" style="--scroll-art:url({scroll})">Takeaway</div><p>{escape(takeaway)}</p></div></aside>'
        # A horizontal rule before Sources belongs with the page boundary, not the takeaway.
        body=re.sub(r'<hr\s*/?>\s*$','',body)
        result.extend([heading,figure,body,closing])
    return "".join(result)

def render(out, published=False, library=False):
    if published:
        verify_publication()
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
    source=source.replace("](record.md)","](https://github.com/databiker/the-way-we-build/blob/main/experiments/publication-intent/chapter-01/record.md)")
    article=markdown.markdown(source,extensions=["tables","fenced_code","sane_lists","toc"])
    article=article.replace('src="art/places/workshop.webp"', 'src="art/places/workshop.webp" class="workshop"')
    article=re.sub(r'(<p><img [^>]+></p>\s*)<p>(?=<em>)',r'\1<p class="caption">',article)
    article=decorate_reading_pages(article,out)
    for name in ("places/factory","places/workshop","characters/robot"):
        dest=out/"art"/(name+".webp");dest.parent.mkdir(parents=True,exist_ok=True)
        with Image.open(ROOT/"design"/(name+".png")) as img:
            img.thumbnail((1650,1650));img.save(dest,"WEBP",quality=92)
    fields=dict(title="A machine that predicts",chapter="A machine that predicts",number="Chapter 1" if published else "Chapter 1 · Candidate",short_title="Chapter 1",subtitle="Engineering dependable systems with probabilistic AI",article=article,help="",ending="" if published else '<p class="endnote">Candidate preview · independent acceptance pending.</p>',reading="chapter",folio="",adjacent='<a href="worker.html#lesson">Further reading · Understanding context</a><a href="copilot.html#lesson">Earlier reading · Before I type anything</a>' if published else "",library='<a href="contents.html">All guides</a>' if library else "")
    template=(ROOT/"site/storybook.html").read_text()
    html=re.sub(r"{{(\w+)}}",lambda m:fields[m[1]],template)
    html=html.replace("<main>", "<main data-page-turn>", 1)
    (out/"index.html").write_text(html)
    print("Candidate preview:",out/"index.html")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True);p.add_argument("--make-plates",action="store_true")
    a=p.parse_args()
    if a.make_plates: plates()
    render(a.out)
