#!/usr/bin/env python3
"""MANUAL bespoke model: Ping, J. J., House (91000373), Hardin.
Built by hand from nomination Section 7 (+ S8 square-massing note) +
Photos PDF p.1 (viewed; p.2 caption facing south, Feb 1989), NOT
generic generator. Text: 1.5-story wood-frame Craftsman, concrete
foundation, gable roof asphalt shingles, eaves simple rafter ends +
simple bracket supports at gable ends; two shed-roofed dormers facing
north and south, three 3-over-1 double-hung wood sash, wood-shingle
siding; siding in three horizontal bands: wood shingles foundation
to 1st-floor sills, narrow lap siding to 1st-floor headers, wider lap
siding upper gable ends; full-width front porch under main roof,
screened; brick chimney north-centre roof, corbelled top; rear/west
small hip-roofed garage, exposed rafter ends, wood shingles, early
1930s contributing. S8: square massing, projecting upper dormers,
ample front porch on battered piers, banded fenestration, low-pitched
roof projecting eaves.
Photo p.1 straight-on front (south): side-gable roof, one wide shed
dormer centred front with 3 windows, enclosed porch continuous
window band, door right of centre up short steps, light shingle
base, garage at left rear, neighbour right (excluded).
Footprint: axis-aligned rectangle 16.47x10.17m, provisional/low
confidence match; wider than the square house in photo. Modeled
house (11.6m, east) + contributing garage (west, rear) within the
footprint, flagged. Overture height 4.76m ~ eave/porch roof zone;
eave 3.85m, ridge 6.9m, chimney 7.6m inferred 1.5-story/photo.
Plan: x east, y north; front/porch south y=-5.08.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P
from manual_lib import write_model, ROOT

REF, GERS = "91000373", "28533ac0-ec21-40f6-87d3-0d01d14af3db"
EAVE, TOTAL = 3.85, 7.6
NOTE = ("Manual model from nomination Section 7 + photo p.1 facing south; "
        "provisional footprint 16.47x10.17m wider than square house in "
        "photo, modeled house east + hip-roof garage west within it, "
        "flagged; eave 3.85m/ridge 6.9m/chimney 7.6m inferred, Overture "
        "height 4.76m not used as ridge.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1,2], "photoPagesZoomed": [1],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-sw.png"],
 "evidenceQuotes": [
  "1*2 story, wood frame, Craftsman style residence sets on a concrete foundation and has a gable roof with asphalt composition shingles",
  "eaves have simple rafter ends with simple bracket supports at the gable ends",
  "two shed-roofed dormers, facing north and south, have three 3-over-l, double-hung wood sash windows, and exterior wood shingle siding",
  "wood shingles extend from the foundation to the sills of the first floor windows; narrow lap siding covers to the headers; wider lap siding covers the upper portions of the gable ends",
  "full width front porch is set under the main body of the roof and is screened",
  "brick chimney, located in the north center portion of the roof has a corbelled top",
  "small, hip-roofed garage with exposed rafter ends, sided with wood shingles",
  "square massing, projecting, upper-level dormers, and ample front porch supported by battered piers"],
 "gaps": [
  "Footprint mismatch flagged: provisional/low-confidence 16.47x10.17m rectangle is wider than the square-massing house in photo; modeled 11.6m house + west garage within footprint rather than stretching house.",
  "Porch in photo is enclosed with window band (text: screened); modeled enclosed as photographed. Rear/north dormer from text, not photographed; side/rear windows inferred.",
  "Heights inferred (no ridge height in text; Overture 4.76m ambiguous); siding bands shown by trim strips, one wall material. No photo textures."]}

# house block
HX0,HX1,HY0,HY1 = -3.4,8.24,-3.2,5.08
RIDGE=6.9
def seg(x0,y0,x1,y1,cx=2.4,cy=0.9): return [x0,y0],[x1,y1],[cx,cy]

def build():
    pts,_=footprint(GERS); B=Builder(pts)
    # house walls (porch front separate at y=-5.08)
    for (x0,y0,x1,y1) in [(HX0,HY0,HX1,HY0),(HX1,HY0,HX1,HY1),(HX1,HY1,HX0,HY1),(HX0,HY1,HX0,HY0)]:
        a,b,ref=seg(x0,y0,x1,y1)
        B.wall(a,b,EAVE,"wall",0,0,ref)
        B.strip(a,b,0,0.5,"trim",0.07,ref)       # concrete foundation
        B.strip(a,b,1.08,1.22,"trim",0.09,ref)   # shingle/lap band break at sills
        B.strip(a,b,2.68,2.82,"trim",0.09,ref)   # lap band break at headers
    # gable roof ridge E-W, overhangs, gable triangles E/W
    for sgn in (-1,1):  # south slope, north slope
        y_e = -5.45 if sgn<0 else 5.45
        B.g.quad("roof",P([HX0-0.45,y_e],EAVE-0.08),P([HX1+0.45,y_e],EAVE-0.08),
                 P([HX1+0.45,0.94],RIDGE),P([HX0-0.45,0.94],RIDGE),u=6,v=3) if sgn<0 else \
        B.g.quad("roof",P([HX1+0.45,y_e],EAVE-0.08),P([HX0-0.45,y_e],EAVE-0.08),
                 P([HX0-0.45,0.94],RIDGE),P([HX1+0.45,0.94],RIDGE),u=6,v=3)
    for x in (HX0,HX1):
        B.g.triangle("wall",P([x,HY0],EAVE),P([x,HY1],EAVE),P([x,0.94],RIDGE))
        # wider-lap gable band + bracket supports + attic window
        a,b,ref=seg(x,HY0,x,HY1)
        B.strip(a,b,EAVE+0.05,EAVE+0.22,"trim",0.06,ref)
        B.window(a,b,0.5,0.85,4.35,5.45,"accent",trim=True,mullions=0,ref=ref)
        for t in (0.08,0.92):
            B.rect(a,b,t,0.18,3.15,3.82,"trim",0.22,ref)  # gable brackets
    # exposed rafter ends under S/N eaves
    for y in (-5.32,5.32):
        x=HX0+0.3
        while x<HX1:
            B.g.box("trim",[x,EAVE-0.22,-y],[0.12,0.16,0.55]); x+=0.85
    # shed dormers south + north, 3 windows each
    for sgn in (-1,1):
        yf = -3.55 if sgn<0 else 5.42   # dormer face plane
        yb = -0.4 if sgn<0 else 2.3
        # face wall + cheeks + shed roof
        a,b,ref=seg(0.1,yf,4.7,yf) if sgn<0 else seg(4.7,yf,0.1,yf)
        B.wall(a,b,6.05,"wall",4.15,0,ref)
        for x in (0.1,4.7):
            aa,bb,rr=seg(x,yf,x,yb)
            # cheek triangle approx as wall quad to roof line
            B.g.triangle("wall",P([x,yf],4.15),P([x,yb],6.35),P([x,yf],6.05))
        c=[[ -0.15,yf-0.25*sgn],[4.95,yf-0.25*sgn],[4.95,yb],[ -0.15,yb]]
        if sgn<0:
            B.g.quad("roof",P(c[0],6.18),P(c[1],6.18),P(c[2],6.48),P(c[3],6.48),u=3,v=2)
        else:
            B.g.quad("roof",P(c[1],6.18),P(c[0],6.18),P(c[3],6.48),P(c[2],6.48),u=3,v=2)
        for x in (0.95,2.4,3.85):
            t=(x-0.1)/4.6 if sgn<0 else (4.7-x)/4.6
            B.window(a,b,t,0.95,4.55,5.85,"accent",trim=True,mullions=0,transom=True,ref=ref)
    # chimney north-centre, corbelled top
    B.g.box("wall",[2.4,5.6,-2.55],[0.85,4.0,0.85])
    B.g.box("trim",[2.4,7.45,-2.55],[1.08,0.3,1.08])
    B.g.box("accent",[2.4,7.62,-2.55],[0.7,0.08,0.7])

    # ---- enclosed full-width porch, south
    a,b,ref=seg(HX0,-5.08,HX1,-5.08)
    B.wall(a,b,3.55,"wall",0,0,ref)
    B.strip(a,b,0,0.5,"trim",0.07,ref)
    B.strip(a,b,1.08,1.22,"trim",0.09,ref)
    def tp(x): return (x-HX0)/(HX1-HX0)
    for x in (-2.55,-1.15,0.25):   # left window band panes
        B.window(a,b,tp(x),1.25,1.35,3.25,"accent",trim=True,mullions=0,ref=ref)
    for x in (3.35,4.85,6.35,7.55):  # right panes
        B.window(a,b,tp(x),1.25,1.35,3.25,"accent",trim=True,mullions=0,ref=ref)
    B.door(a,b,tp(1.85),w=1.05,h0=0.55,h1=3.05,mat="accent",ref=ref,transom_h=0.0)
    B.steps(a,b,tp(1.85),w=1.7,top=0.55,nsteps=3,ref=ref)
    # battered piers (stacked, wider at base) corners + door
    for x in (HX0+0.25,1.05,2.65,HX1-0.25):
        for i,(h0,h1,w) in enumerate([(0,1.2,0.62),(1.2,2.4,0.5),(2.4,3.55,0.4)]):
            B.g.box("wall",[x,(h0+h1)/2,5.22],[w,h1-h0,0.42])
    # porch side walls/windows
    for x in (HX0,HX1):
        aa,bb,rr=seg(x,-5.08,x,HY0) if x==HX1 else seg(x,HY0,x,-5.08)
        B.wall(aa,bb,3.55,"wall",0,0,rr)
        B.window(aa,bb,0.5,1.15,1.35,3.1,"accent",trim=True,mullions=0,ref=rr)
    # house windows behind porch (barely visible) + sides/rear
    a,b,ref=seg(HX0,HY0,HX1,HY0)
    for x in (-1.5,2.4,6.2):
        B.window(a,b,tp(x),1.15,1.3,2.65,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref=seg(HX1,HY0,HX1,HY1)
    for t in (0.3,0.72):
        B.window(a,b,t,1.15,1.3,2.65,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref=seg(HX0,HY1,HX0,HY0)
    for t in (0.3,0.72):
        B.window(a,b,t,1.15,1.3,2.65,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref=seg(HX1,HY1,HX0,HY1)
    for x in (6.4,2.4,-1.6):
        B.window(a,b,(HX1-x)/(HX1-HX0),1.15,1.3,2.65,"accent",trim=True,mullions=1,ref=ref)
    B.door(a,b,(HX1-4.6)/(HX1-HX0),w=1.0,h0=0.3,h1=2.5,mat="accent",ref=ref)

    # ---- garage west/rear, hip roof, shingle siding
    GX0,GX1,GY0,GY1=-8.24,-3.85,-0.6,5.08
    for (x0,y0,x1,y1) in [(GX0,GY0,GX1,GY0),(GX1,GY0,GX1,GY1),(GX1,GY1,GX0,GY1),(GX0,GY1,GX0,GY0)]:
        a,b,ref=seg(x0,y0,x1,y1,cx=-6.0,cy=2.2)
        B.wall(a,b,2.65,"wall",0,0,ref)
        B.strip(a,b,0,0.4,"trim",0.06,ref)
    # hip roof
    e=[ [GX0-0.35,GY0-0.35],[GX1+0.35,GY0-0.35],[GX1+0.35,GY1+0.35],[GX0-0.35,GY1+0.35] ]
    r=[[ -7.15,2.24],[-4.95,2.24]]
    B.g.quad("roof",P(e[0],2.65),P(e[1],2.65),P(r[1],4.05),P(r[0],4.05),u=3,v=2)
    B.g.quad("roof",P(e[2],2.65),P(e[3],2.65),P(r[0],4.05),P(r[1],4.05),u=3,v=2)
    B.g.triangle("roof",P(e[1],2.65),P(e[2],2.65),P(r[1],4.05))
    B.g.triangle("roof",P(e[3],2.65),P(e[0],2.65),P(r[0],4.05))
    a,b,ref=seg(GX0,GY0,GX1,GY0,cx=-6.0,cy=2.2)
    B.rect(a,b,0.5,2.7,0.15,2.25,"accent",0.08,ref)  # garage door south
    for t in (0.22,0.5,0.78):
        B.rect(a,b,t,0.14,0.15,2.25,"trim",0.12,ref)
    a,b,ref=seg(GX0,GY1,GX0,GY0,cx=-6.0,cy=2.2)
    B.window(a,b,0.5,0.95,1.25,2.25,"accent",trim=True,mullions=0,ref=ref)
    return B

def main():
    result=write_model(REF,"Ping, J. J., House",GERS,build(),
                       [0.95,0.93,0.88,1],[0.42,0.40,0.38,1],[0.16,0.20,0.24,1],
                       EAVE,TOTAL,NOTE,texture="clapboard")
    out={"ref":REF,"name":"Ping, J. J., House","manual":True,"method":"manual-bespoke",
         "script":f"models/montana/big_horn/91000373/sculpt.py","model":f"public/models/montana/{REF}.gltf",
         "bytes":result["bytes"],"triangles":result["triangles"],
         "eaveHeightM":EAVE,"totalHeightM":TOTAL,"heightNote":NOTE,
         "iterations":REVIEW["iterations"],"gaps":REVIEW["gaps"],
         "materials":{"nrhpAssetUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
           "textPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
           "photosPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
           "textCache":f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch)",
           "photosCache":f".cache-nrhp-photos/{REF}.pdf",
           "photoPagesViewed":REVIEW["photoPagesViewed"],"photoPagesZoomed":REVIEW["photoPagesZoomed"],
           "evidenceQuotes":REVIEW["evidenceQuotes"],"gersId":GERS,
           "review":f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
           "reviewRenders":REVIEW["renders"],"script":f"models/montana/big_horn/91000373/sculpt.py"},
         "provenanceNote":"Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result["bytes"],result["triangles"])

if __name__=="__main__":
    main()
