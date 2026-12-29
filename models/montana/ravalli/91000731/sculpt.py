#!/usr/bin/env python3
"""MANUAL bespoke: Clark, Jennie, House (91000731), Stevensville, 423 Pine.
Read Section 7 + Photos pp.1,3 (east+north, south+east; pp.2,4 captions).
Text: Craftsman bungalow parallel to street (Pine east), front-facing porch
projects ~3ft under gently pitched gable, exposed rafter tails + decorative
brackets, square posts on cobblestone piers, entry right of center (north),
wrought-iron railing, bands clapboard/shingle (wide/narrow shingles below
sills, clapboard to lintels, square-butt shingles in gable ends), 1/1 wood
double-hung except 15/1 wider facade windows + 10/1 north, small horizontal
basement windows N+S, two hip-roofed rear (west) extensions, brick interior
chimney slightly north of center in side-gable roof. Contributing garage SW
+ shed NW are separate outbuildings, not in house footprint, not modeled.
Photos: light clapboard, dark shingled gable ends, dark raised basement,
porch at north end of east facade with stone piers, broad eaves.
Footprint: main 9.3x13.8m + west rear extension + east porch protrusion
centered y-3.2..3.0; photos place porch in north half, so porch shifted
north (flagged). Overture height 4.35 approx eave-ish; eave 3.6, ridge 6.4
by photo proportions (manifest total 8.26 too tall for 1-story bungalow).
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
from manual_common import Builder, footprint, P, render
from manual_lib import write_model, ROOT
REF,GERS="91000731","81b9c512-9e65-4a60-9104-1026795f628f"
EAVE,TOTAL=3.6,7.3
NOTE="Manual from Sec.7+photos pp.1,3. Main+west extensions from footprint; porch shifted north per photos vs centered footprint protrusion (flagged). Eave 3.6/ridge 6.4/chimney 7.3 by photo; Overture 4.35 approx."
REVIEW={"iterations":2,"photoPagesViewed":[1,2,3,4],
 "renders":[f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2-se.png"],
 "evidenceQuotes":["Craftsman style bungalow that is oriented parallel to the street with a front-facing porch that projects approximately 3 feet and is covered by a gently pitched gable roof","The roof features exposed rafter tails and decorative support brackets","porch roof is supported by square posts set on cobble stone piers","front entry protected by the porch is located right of center","bands of clapboard and shingle siding","square butt shingles in the gable ends","15-over-1, wider windows of the facade and the smaller 10-over-1 window on the north elevation","Two hip-roofed rear extensions of the house protrude from the west elevation","brick interior chimney is located slightly north of center"],
 "gaps":["Contributing garage (SW) and shed (NW) not modeled: separate outbuildings outside house footprint.","Porch position: photos show north-half porch, footprint protrusion is centered (see footprintMismatch); siding bands approximated, colors from B/W photos (light walls/dark gables/basement).","Rear extension split into two hip volumes per text; footprint merges them."],
 "footprintMismatch":"Minor: footprint main block and west rear extension fit, but its east porch protrusion is centered (y -3.2..3.0) whereas both photos and 'entry right of center' place the porch in the north half of the east facade; porch sculpted at y 0.8..6.2, slightly north of the polygon protrusion. Contributing garage/shed are outside this footprint and not modeled."}
def vol(B,x0,x1,y0,y1,h0,h1,mat="wall",top=False):
    c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]; ref=[(x0+x1)/2,(y0+y1)/2]
    for i in range(4): B.wall(c[i],c[(i+1)%4],h1,mat,h0,0.0,ref)
    if top: B.g.quad(mat,P(c[0],h1),P(c[3],h1),P(c[2],h1),P(c[1],h1),u=3,v=2)
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    X0,X1,Y0,Y1=-3.6,5.7,-6.9,6.9; ref=[1,0]
    vol(B,X0,X1,Y0,Y1,0,EAVE)
    faces=[([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0]),([X0,Y0],[X1,Y0])]
    for a,b in faces:
        B.strip(a,b,0,0.95,"accent",0.09,ref)       # dark raised basement (photo)
        B.strip(a,b,0.95,1.50,"roof",0.06,ref)     # shingle band below sills
        B.strip(a,b,3.05,3.25,"trim",0.08,ref)
    # side gable roof, ridge N-S, broad eaves, dark shingle gable ends
    B.g.quad("roof",P([X1+0.55,Y0-0.45],EAVE),P([X1+0.55,Y1+0.45],EAVE),P([1.05,Y1+0.45],6.4),P([1.05,Y0-0.45],6.4),u=5,v=3)
    B.g.quad("roof",P([X0-0.55,Y1+0.45],EAVE),P([X0-0.55,Y0-0.45],EAVE),P([1.05,Y0-0.45],6.4),P([1.05,Y1+0.45],6.4),u=5,v=3)
    for y in (Y0,Y1):
        B.g.triangle("roof",P([X0,y],EAVE),P([X1,y],EAVE),P([1.05,y],6.4))
        B.rect([X0,y],[X1,y],0.5,0.7,4.3,5.3,"accent",0.07,[1,0]) if y>0 else None
    # exposed rafter tails E/W
    for x in (X1+0.45,X0-0.45):
        for i in range(14):
            y=Y0+0.4+i*0.98; B.g.box("trim",[x,EAVE-0.12,-y],[0.55,0.11,0.13])
    # east facade: wide 15/1 windows south, entry+window under porch north
    a,b=[X1,Y0],[X1,Y1]
    for t in (0.16,0.38): B.window(a,b,t,1.7,1.55,3.0,"accent",mullions=2,ref=ref)
    B.window(a,b,0.60,1.5,1.55,3.0,"accent",mullions=2,ref=ref)
    B.door(a,b,0.80,w=1.05,h0=0.95,h1=3.05,mat="accent",ref=ref,transom_h=0.0)
    # south gable (photo p.3: two windows) + north (10/1 + picture)
    a,b=[X1,Y0],[X0,Y0]
    for t in (0.32,0.68): B.window(a,b,t,0.95,1.55,3.0,"accent",ref=ref)
    for t in (0.32,0.68): B.window(a,b,t,1.15,0.25,0.75,"accent",ref=ref)
    a,b=[X0,Y1],[X1,Y1]
    B.window(a,b,0.35,1.25,1.55,3.0,"accent",mullions=1,ref=ref)
    B.window(a,b,0.72,1.7,1.55,3.0,"accent",mullions=1,ref=ref)
    for t in (0.35,0.72): B.window(a,b,t,1.15,0.25,0.75,"accent",ref=ref)
    # west wall windows above extensions
    a,b=[X0,Y1],[X0,Y0]
    for t in (0.14,0.86): B.window(a,b,t,1.1,1.55,3.0,"accent",ref=ref)
    # two hip-roofed rear (west) extensions
    for (y0,y1) in ((-3.2,-0.1),(0.2,2.7)):
        vol(B,-8.45,X0,y0,y1,0,3.15)
        a,b=[-8.45,y1],[-8.45,y0]; B.strip(a,b,0,0.95,"accent",0.09,[-6,0])
        B.window(a,b,0.5,1.3,1.5,2.85,"accent",mullions=1,ref=[-6,0])
        e=[[-8.75,y0-0.3],[-3.35,y0-0.3],[-3.35,y1+0.3],[-8.75,y1+0.3]]; r=[[-7.0,(y0+y1)/2],[-5.1,(y0+y1)/2]]
        B.g.triangle("roof",P(e[0],3.15),P(e[1],3.15),P(r[1],4.55)) if False else None
        B.g.quad("roof",P(e[0],3.15),P(e[1],3.15),P(r[1],4.55),P(r[0],4.55),u=3,v=2)
        B.g.quad("roof",P(e[2],3.15),P(e[3],3.15),P(r[0],4.55),P(r[1],4.55),u=3,v=2)
        B.g.triangle("roof",P(e[3],3.15),P(e[0],3.15),P(r[0],4.55))
        B.g.triangle("roof",P(e[1],3.15),P(e[2],3.15),P(r[1],4.55))
    # front porch, north half east: deck, cobble piers, square posts, gable
    vol(B,X1,7.05,0.8,6.2,0,0.95,"accent",top=True)
    for y in (1.05,3.5,5.95):
        vol(B,6.55,7.15,y-0.32,y+0.32,0,1.75,"accent")          # cobblestone pier
        B.g.box("trim",[6.85,2.55,-y],[0.24,1.65,0.24])        # square post
        B.g.box("trim",[6.85,3.32,-y],[0.55,0.14,0.55])        # bracket/capital
    for y in (2.3,4.7):  # iron railing between piers
        B.g.box("accent",[7.02,1.55,-y],[0.06,0.07,2.1])
        for dy in (-0.8,-0.4,0,0.4,0.8): B.g.box("accent",[7.02,1.25,-y-dy],[0.045,0.6,0.045])
    # porch gable roof facing east, ridge E-W at y=3.5
    B.g.quad("roof",P([5.45,0.45],3.70),P([7.45,0.45],3.70),P([7.45,3.5],5.05),P([5.45,3.5],5.05),u=3,v=2)
    B.g.quad("roof",P([7.45,6.55],3.70),P([5.45,6.55],3.70),P([5.45,3.5],5.05),P([7.45,3.5],5.05),u=3,v=2)
    B.g.triangle("trim",P([7.15,0.8],3.70),P([7.15,6.2],3.70),P([7.15,3.5],5.05))
    B.g.triangle("roof",P([7.22,1.5],3.85),P([7.22,5.5],3.85),P([7.22,3.5],4.85))
    for y in (1.2,2.2,3.5,4.8,5.8): B.g.box("trim",[7.35,3.57,-y],[0.5,0.11,0.13])
    B.steps([7.05,6.2],[7.05,0.8],0.28,w=1.6,top=0.95,nsteps=3,ref=[1,3.5])
    # brick chimney slightly north of center
    vol(B,0.65,1.45,1.1,1.9,5.2,7.05,"roof")
    vol(B,0.55,1.55,1.0,2.0,7.05,7.3,"accent",top=True)
    return B
def main():
    result=write_model(REF,"Clark, Jennie, House",GERS,build(),[0.82,0.78,0.68,1],[0.36,0.32,0.28,1],[0.16,0.18,0.20,1],EAVE,TOTAL,NOTE,texture="clapboard")
    cols={"wall":(0.82,0.78,0.68),"roof":(0.36,0.32,0.28),"trim":(0.92,0.90,0.84),"accent":(0.16,0.18,0.20)}
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][1],-45,13,40,target=(0,2.6,0),colors=cols)
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][2],45,13,40,target=(0,2.6,0),colors=cols)
    out={"ref":REF,"name":"Clark, Jennie, House","manual":True,"method":"manual-bespoke","script":f"models/montana/ravalli/91000731/sculpt.py","model":f"public/models/montana/{REF}.gltf","bytes":result["bytes"],"triangles":result["triangles"],"eaveHeightM":EAVE,"totalHeightM":TOTAL,"iterations":REVIEW["iterations"],"gaps":REVIEW["gaps"],"review":f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md","renders":REVIEW["renders"],"footprintMismatch":REVIEW["footprintMismatch"],
     "materials":{"npsTextPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf","npsPhotosPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf","nrhpAssetUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}","textCache":f".cache-nrhp-text/{REF}.txt","photosCache":f".cache-nrhp-photos/{REF}.pdf","photoPagesViewed":REVIEW["photoPagesViewed"],"evidenceQuotes":REVIEW["evidenceQuotes"],"gersId":GERS,"overtureRelease":"2026-11-18.0"}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result)
if __name__=="__main__": main()
