"""Local, deterministic presentation utilities. All rendered results remain drafts."""
import argparse
if __package__:
    from .funding import reconcile
else:
    from funding import reconcile
import copy
import hashlib
import json
import math
import shutil
import subprocess
import tempfile
from decimal import Decimal
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
W, H = 13.333333, 7.5

def read(path):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "Duplicate JSON key: "+key)
            result[key] = value
        return result
    def reject_constant(value):
        raise ValueError("Nonfinite value: "+value)
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=pairs, parse_constant=reject_constant)


def write(path, data):
    with Path(path).open("x", encoding="utf-8") as out:
        json.dump(data, out, ensure_ascii=False, indent=2, allow_nan=False)
        out.write("\n")

def require(condition, message):
    if not condition:
        raise ValueError(message)

def index(rows):
    result = {}
    for row in rows:
        require(row["id"] not in result, "Duplicate ID: "+row["id"])
        result[row["id"]] = row
    return result

def rgb(s):
    return RGBColor.from_string(s.upper())

def luminance(s):
    c = [int(s[i:i+2],16)/255 for i in (0,2,4)]
    c = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
    return sum(a*b for a,b in zip(c,[.2126,.7152,.0722]))

def contrast(a,b):
    x,y = sorted([luminance(a),luminance(b)])
    return (y+.05)/(x+.05)

def validate(kind, data):
    require(kind in ("render-spec","deck-record"), "Unknown schema")
    spec=read(ROOT/"schema"/(kind+".schema.json"))
    if kind=="deck-record":
        # Resolve only the bundled model schema. No network resolution.
        spec["$id"]="https://create-pitch-deck.invalid/deck-record.schema.json"
        registry=Registry().with_resource("https://create-pitch-deck.invalid/model-record.schema.json",Resource.from_contents(read(ROOT/"schema/model-record.schema.json")))
        Draft202012Validator(spec,registry=registry,format_checker=FormatChecker()).validate(data)
        validate_business(data)
        return
    Draft202012Validator(spec).validate(data)
    sources, metrics = index(data["sources"]), index(data["metrics"])
    index(data["slides"])
    th = data["theme"]
    require(contrast(th["ink"],th["background"])>=4.5 and contrast(th["accent"],th["background"])>=4.5, "Text/background contrast below 4.5")
    require(data["slides"][0]["layout"]=="cover", "First slide must be cover")
    for m in metrics.values():
        require(math.isfinite(m["value"]), "Nonfinite metric")
        require(m["source_id"] in sources, "Unresolved metric source")
        if data["kind"]=="fictional":
            require(m["status"]=="fictional", "Fictional metrics must be labeled")
        else:
            require(m["status"]!="fictional", "Fictional metric in real/concept deck")
        if data["kind"]=="concept":
            require(m["status"] in ("estimate","assumption","forecast"), "Concept metrics must be hypothetical")
    for s in data["slides"]:
        require(len(set(s["metric_ids"]))==len(s["metric_ids"]), "Duplicate slide metric")
        require(len(set(s["source_ids"]))==len(s["source_ids"]), "Duplicate slide source")
        require(all(i in sources for i in s["source_ids"]), "Unresolved slide source")
        require(all(i in metrics for i in s["metric_ids"]), "Unresolved slide metric")
        require(all(metrics[i]["source_id"] in s["source_ids"] for i in s["metric_ids"]), "Metric source missing on slide")
        l=s["layout"]; n=len(s["body"]); k=len(s["metric_ids"])
        require(len(" | ".join(sources[i]["label"] for i in s["source_ids"]))<=150, "Use short source labels")
        require(not s["rows"] or l=="table", "Rows only supported in table")
        require(not k or l in ("metrics","bar","line"), "Metrics require metric/chart layout")
        require(not s["labels"] or l in ("columns","process"), "Unexpected labels")
        if l=="cover": require(n<=1,"Cover allows one subtitle")
        if l=="statement": require(1<=n<=3,"Statement allows 1–3 paragraphs")
        if l=="columns": require(n==2 and len(s["labels"])==2,"Two columns required")
        if l=="metrics": require(1<=k<=3 and n<=1,"Metrics layout allows 1–3 metrics and one caption")
        if l in ("bar","line"):
            require(luminance(th["background"]) >= .5 and contrast(th["ink"],"FFFFFF") >= 4.5 and contrast(th["accent"],"FFFFFF") >= 4.5, "Native chart layouts require a light background and dark chart colors")
            require(2<=k<=6 and n<=1,"Chart allows 2–6 observations and one caption")
            ms=[metrics[i] for i in s["metric_ids"]]
            require(len({(m["label"],m["unit"],m["status"]) for m in ms})==1,"Chart must use one comparable series")
            require(len({m["period"] for m in ms})==k,"Duplicate chart period")
            require(all(abs(m["value"])<=1e12 for m in ms),"Chart exceeds supported range")
        if l=="process": require(2<=n<=4 and len(s["labels"])==n,"Process needs 2–4 named steps")
        if l=="table":
            require(n<=1 and 2<=len(s["rows"])<=7,"Table needs header and 1–6 data rows")
            width=len(s["rows"][0]); require(2<=width<=5 and all(len(r)==width for r in s["rows"]),"Ragged table")
    return data

def validate_business(data):
    sources,claims,metrics,slides,modules,reviews=(index(data[k]) for k in ("sources","claims","metrics","slides","modules","reviews"))
    def refs(ids,target,label):
        require(all(i in target for i in ids),"Unresolved "+label)
    for c in claims.values():
        refs(c["source_ids"],sources,"claim source")
        refs(c["metric_ids"],metrics,"claim metric")
        if c["status"]=="verified": require(c["source_ids"],"Verified claim needs source")
    for m in metrics.values():
        refs(m["source_ids"],sources,"metric source")
        refs(m["assumption_claim_ids"],claims,"metric assumption")
        if m["status"]=="unknown":
            require(m["value"] is None and bool(m["missing_reason"]),"Unknown metric needs null and reason")
        else:
            require(m["value"] is not None and math.isfinite(m["value"]),"Missing/nonfinite metric")
            require(m["source_ids"] or m["assumption_claim_ids"],"Metric needs source or assumption")
    engines=index(data["business"]["revenue_engines"])
    seen=set()
    for model in data["model_records"]:
        ident=model["engine_id"]
        require(ident in engines and ident not in seen,"Unknown/duplicate revenue engine")
        require(model["model"]==engines[ident]["model"],"Model mismatch")
        seen.add(ident)
        for obs in model["fields"].values():
            refs(obs["claim_ids"],claims,"model claim")
            refs(obs["metric_ids"],metrics,"model metric")
    require(seen==set(engines),"Every revenue engine needs a model record")
    index(data["business"]["material_questions"])
    for risk in index(data["business"]["risks"]).values():
        refs(risk["claim_ids"],claims,"risk claim")
    for module in modules.values():
        for obs in module["observations"]:
            refs(obs["claim_ids"],claims,"module claim")
            refs(obs["metric_ids"],metrics,"module metric")
            if obs["status"]=="available": require(obs["claim_ids"] or obs["metric_ids"],"Available observation needs evidence")
    variants={}
    for slide in slides.values():
        refs(slide["claim_ids"],claims,"slide claim")
        refs(slide["metric_ids"],metrics,"slide metric")
        variants.setdefault(slide["variant"],[]).append(slide["order"])
    for orders in variants.values():
        require(sorted(orders)==list(range(1,len(orders)+1)),"Slide order must be contiguous")
    for review in reviews.values(): refs(review["slide_ids"],slides,"review slide")

def add_text(slide, text, x,y,w,h, theme, size=20, bold=False, color=None, align=None):
    shape=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf=shape.text_frame
    tf.clear(); tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    p=tf.paragraphs[0]; p.text=text
    p.font.name="Liberation Sans"; p.font.size=Pt(size); p.font.bold=bold
    p.font.color.rgb=rgb(color or theme["ink"])
    if align is not None: p.alignment=align
    return shape

def box(slide,x,y,w,h,color):
    shape=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x),Inches(y),Inches(w),Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb=rgb(color); shape.line.fill.background()
    return shape

def fmt(m):
    # Keep the supplied decimal precision; no silent significant-digit rounding.
    value = Decimal(str(m["value"]))
    number = format(value, ",f")
    if "." in number:
        number = number.rstrip("0").rstrip(".")
    return number + " " + m["unit"]

def render(data, dest, pdf=False, funding=None):
    validate("render-spec",data)
    bridge = reconcile(funding) if funding is not None else None
    office = shutil.which("libreoffice") or shutil.which("soffice")
    if pdf:
        require(office, "LibreOffice required for PDF")
    dest=Path(dest)
    dest.mkdir(parents=True,exist_ok=False)
    th=data["theme"]; ms=index(data["metrics"]); ss=index(data["sources"])
    p=Presentation(); p.slide_width=Inches(W); p.slide_height=Inches(H)
    p.core_properties.title=data["company"]+" | working draft"
    for i,s in enumerate(data["slides"],1):
        slide=p.slides.add_slide(p.slide_layouts[6])
        slide.background.fill.solid(); slide.background.fill.fore_color.rgb=rgb(th["background"])
        l=s["layout"]; body=s["body"]; labels=s["labels"]; m=[ms[j] for j in s["metric_ids"]]
        box(slide,.55,.42,.10,.36,th["accent"])
        add_text(slide,s["eyebrow"].upper(),.78,.42,11.8,.34,th,13,True,th["accent"])
        add_text(slide,s["title"],.65,.95,12.0,1.23,th,32 if l!="cover" else 40,True)
        if l=="cover":
            if body: add_text(slide,body[0],.7,3.2,10.8,1.5,th,26)
        elif l=="statement":
            for j,t in enumerate(body):
                add_text(slide,t,.75,2.35+j*1.22,11.6,1.12,th,24)
        elif l=="columns":
            for j in range(2):
                x=.75+j*6.02
                box(slide,x,2.45,5.65,.045,th["accent"])
                add_text(slide,labels[j],x,2.65,5.5,.8,th,23,True)
                add_text(slide,body[j],x,3.6,5.5,2.55,th,21)
        elif l=="metrics":
            step=12/len(m)
            for j,v in enumerate(m):
                x=.68+j*step
                add_text(slide,v["label"],x,2.5,step-.22,.85,th,19,True)
                add_text(slide,fmt(v),x,3.42,step-.22,1.15,th,32,True,th["accent"])
                add_text(slide,v["period"]+" | "+v["status"].replace("_"," "),x,4.75,step-.22,.83,th,16)
            if body: add_text(slide,body[0],.75,5.85,11.8,.7,th,15)
        elif l in ("bar","line"):
            add_text(slide,m[0]["label"]+" ("+m[0]["unit"]+") | "+m[0]["status"].replace("_"," "),.7,2.15,12,.4,th,16,True)
            chartdata=CategoryChartData(); chartdata.categories=[v["period"] for v in m]
            chartdata.add_series(m[0]["label"],[v["value"] for v in m])
            chart=slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED if l=="bar" else XL_CHART_TYPE.LINE_MARKERS, Inches(.75),Inches(2.62),Inches(11.85),Inches(3.45),chartdata).chart
            chart.has_legend=False; chart.has_title=False
            chart.category_axis.tick_labels.font.size=Pt(12); chart.category_axis.tick_labels.font.color.rgb=rgb(th["ink"])
            chart.value_axis.tick_labels.font.size=Pt(12); chart.value_axis.tick_labels.font.color.rgb=rgb(th["ink"])
            chart.value_axis.minimum_scale=min(0,min(v["value"] for v in m))*1.12
            chart.value_axis.maximum_scale=max(0,max(v["value"] for v in m))*1.12 or 1
            chart.value_axis.has_major_gridlines=True
            series=chart.series[0]
            if l=="bar":
                series.format.fill.solid(); series.format.fill.fore_color.rgb=rgb(th["accent"])
            else:
                series.format.line.color.rgb=rgb(th["accent"]); series.format.line.width=Pt(2.5)
                series.marker.format.fill.solid(); series.marker.format.fill.fore_color.rgb=rgb(th["accent"])
            if body: add_text(slide,body[0],.75,6.1,11.8,.58,th,14)
        elif l=="table":
            rows=s["rows"]; nr,nc=len(rows),len(rows[0])
            table=slide.shapes.add_table(nr,nc,Inches(.7),Inches(2.45),Inches(11.9),Inches(3.5)).table
            for j,row in enumerate(rows):
                for k,v in enumerate(row):
                    cell=table.cell(j,k); cell.text=v
                    cell.fill.solid(); cell.fill.fore_color.rgb=rgb(th["ink"] if j==0 else th["background"])
                    cell.margin_left=cell.margin_right=Inches(.11)
                    for para in cell.text_frame.paragraphs:
                        para.font.name="Liberation Sans"; para.font.size=Pt(15 if nc>=4 else 17)
                        para.font.bold=j==0; para.font.color.rgb=rgb(th["background"] if j==0 else th["ink"])
            if body: add_text(slide,body[0],.75,6.1,11.8,.58,th,14)
        elif l=="process":
            step=12/len(body)
            for j,t in enumerate(body):
                x=.72+j*step
                add_text(slide,str(j+1).zfill(2),x,2.45,step-.25,.7,th,26,True,th["accent"])
                box(slide,x,3.2,step-.35,.04,th["accent"])
                add_text(slide,labels[j],x,3.43,step-.28,1,th,20,True)
                add_text(slide,t,x,4.48,step-.28,1.9,th,17)
        source=" | ".join(ss[j]["label"] for j in s["source_ids"])
        if source: add_text(slide,source,.7,6.78,11.8,.28,th,10)
        status=("FICTIONAL EXERCISE" if data["kind"]=="fictional" else "CONCEPT" if data["kind"]=="concept" else "WORKING DRAFT")
        add_text(slide,status+"  /  DRAFT  /  "+str(i).zfill(2),.7,7.13,11.8,.22,th,10,True,th["accent"])
        slide.notes_slide.notes_text_frame.text=s["id"]+"\n"+s["notes"]+"\nSources: "+source
    out=dest/"deck.pptx"; p.save(out)
    require(len(Presentation(out).slides)==len(data["slides"]),"PPTX reopening failed")
    files=[out]
    # Keep editable chart inputs and their slide mapping beside the native workbook.
    inputs = dest/"chart-inputs.json"
    write(inputs, [{"slide":s["id"], "series":[ms[m] for m in s["metric_ids"]]}
                   for s in data["slides"] if s["layout"] in ("line", "bar")])
    files.append(inputs)
    if bridge is not None:
        for name, record in (("funding-input.json", funding), ("funding-check.json", bridge)):
            write(dest/name, record)
            files.append(dest/name)
    if pdf:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([office,"-env:UserInstallation="+Path(tmp).as_uri(),"--headless","--convert-to","pdf","--outdir",str(dest.resolve()),str(out.resolve())],check=True,timeout=120,capture_output=True)
        pdfpath=dest/"deck.pdf"; require(pdfpath.is_file() and pdfpath.stat().st_size>0,"PDF export failed")
        if shutil.which("pdfinfo"):
            info=subprocess.check_output(["pdfinfo",str(pdfpath)],text=True)
            pages=next(int(line.split(":")[1]) for line in info.splitlines() if line.startswith("Pages:"))
            require(pages==len(data["slides"]),"PDF page count mismatch")
        files.append(pdfpath)
    write(dest/"manifest.json",{"status":"draft","slide_count":len(data["slides"]),"artifacts":[{"file":x.name,"sha256":hashlib.sha256(x.read_bytes()).hexdigest()} for x in files],"checks":{"schema":"passed","pptx_reopen":"passed","visual":"not_run","evidence":"not_run","finance":"not_run","target_format":"not_run"},"limitations":["Rendered files are drafts; inspect every slide and verify financial and source claims before release."]})

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    v=sub.add_parser("validate"); v.add_argument("kind"); v.add_argument("input")
    r=sub.add_parser("render"); r.add_argument("input"); r.add_argument("output"); r.add_argument("--pdf",action="store_true")
    r.add_argument("--funding",help="Optional single-currency funding plan in integer minor units")
    a=p.parse_args()
    if a.command=="validate": validate(a.kind,read(a.input)); print("Validation passed")
    elif a.command=="render": render(read(a.input),a.output,a.pdf,read(a.funding) if a.funding else None)

if __name__=="__main__":
    main()
