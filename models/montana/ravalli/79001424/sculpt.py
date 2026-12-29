#!/usr/bin/env python3
"""MANUAL bespoke model: Ravalli County Courthouse (79001424), Hamilton.
Built by hand from nomination Section 7 + Photos PDF p.1 (viewed;
p.2 caption only), NOT generic generator.
Text: nearly square mass 62x72ft, central front entry north projecting,
rear entry opposite; four stepped-out brick pavilions at corners capped
by twin pediments except NW pavilion sponsoring single tower; generally
unbroken hip roof; uncoursed stone rubble basement rising few ft, two
basement passages NE wall; two-story dark reddish-brown brick common
bond, starter header course; pavilions enclose centre wall, single
aligned windows in pavilions, four windows each floor central block;
basement square openings, 1st elongated 1/1 sash + fixed transom, stone
sills on brick stringcourse, paired stringcourses + flat relieving
arches; 2nd paired double-hung with half-round transoms, pronounced
brick arches colliding/springing from shared pilaster strips, corbelled
stringcourse; wooden Federal cornice (1900 paper: galvanized cornice,
tin roof), hip wooden shingles, terracotta ridge tiles; pediments with
three small bricked-in lancet arches; NW tower: stair bands five arched
openings (alternate blind) north/west + five rectangular below west,
rises two stories above roof, square story two narrow sash north/west,
corner pilasters corbelled, three brick tiers, wooden cornice, finials
(ball/shaft/podium) on corner capitols, brick octagonal drum with
pilaster/frieze + wooden cornice, dome (wood frame) following octagon,
open circular cupola like Lysicrates, flagpole; square brick chimney
corbelled + wooden louvred cupola west of ridge; faces north, original
monumental brick portico semi-circular arch replaced 1930s by brick
enclosed porch, parapet disguising gable roof, glass-block sidelights,
granite steps; 1974 new structure east intersecting 1st-story centre.
Photo p.1 NW oblique in snow: west facade left (4 central arched 2nd +
pavilion arches, pedimented pavilions breaking eaves, low wing at far
left/rear), north facade compressed right with entry porch under/near
tower, square tower + octagonal drum + dome + cupola finial.
Footprint local u=ENE (6deg), v=NNW: main u-12.2..7.5 (19.7m=65ft vs
text 62ft) x v-10.7..12.45 (23.1m=76ft vs 72ft), east wing u7.5..16.0
v-9.55..1.0. Overture height 6.5m too low for basement+2 tall stories
+hip (flagged): eave 8.8m, hip ridge 11.7m, dome/cupola/flagpole to
20.1m by photo proportions.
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

REF, GERS = "79001424", "1633a050-83ed-49e5-a0b9-ef91f07589af"
EAVE, TOTAL = 8.8, 20.1
NOTE = ("Manual model from nomination Section 7 + photo p.1 NW oblique; "
        "footprint main 19.7x23.1m vs text 62x72ft (18.9x21.9m) flagged, "
        "east wing modeled low; Overture height 6.5m rejected as eave "
        "(flagged), eave 8.8m/ridge 11.7m/tower dome cupola flagpole "
        "20.1m inferred from stories + photo proportions.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1,2], "photoPagesZoomed": [1],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "evidenceQuotes": [
  "nearly square mass, 62 ft x 72 ft; centrally located front entry (to the north) that projects out",
  "Four stepped-out brick pavillions mark the corners and are all capped by twin pediments except for the northwest pavillion which sponsors a single tower",
  "generally unbroken hip roof",
  "uncoursed stone rubble basement that rises a few feet above grade",
  "two story elevation above is built of well-fired dark reddish brown brick laid in common bond",
  "Single alligned windows establish each floor level in the pavillions, while four windows penetrate the wall surface on each floor of the central block",
  "first floor into elongated one-over-one sash windows; fixed transom window above",
  "second story windows produce paired double hung windows; transom windows become half-round windows bisected by a mullion",
  "arches collide and spring from shared pilaster strips set between each of the windows",
  "Three small bricked-in lancet arches fill in the interior space of the pediment",
  "tower rises two stories above the roof; square and contains two narrow square headed sash windows on the north and west side",
  "Above the square tower rises a brick octagonal drum; dome roof follows the octagonal shape; open circular cupola tops the tower; flag pole centered above",
  "square brick chimney whose crest is corbelled out, and a wooden rectangular cupola with wooden louvres, west of the roof ridge",
  "original entry replaced with a brick enclosed porch; parapet facade disguises gable porch roof and glass block windows"],
 "gaps": [
  "Footprint-vs-text flagged: main block 19.7x23.1m vs text 18.9x21.9m; east wing in footprint (1974 structure) modeled as low wing, not visible in NW photo view; low wing at photo left/rear not separately in footprint.",
  "Height flagged: Overture 6.5m cannot be eave for basement + two tall stories; heights inferred from photo proportions, tower/dome/cupola approximate.",
  "Entry porch modeled central-north per text (photo compresses north facade, porch appears under tower); pediment lancets, blind stair arches and glass block simplified; no photo textures."]}

TH=math.radians(6); U=(math.cos(TH),math.sin(TH)); V=(-math.sin(TH),math.cos(TH))
def T(u,v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
def seg(u0,v0,u1,v1,cu=-2.3,cv=0.9): return T(u0,v0),T(u1,v1),T(cu,cv)
U0,U1,V0,V1=-12.2,7.5,-10.7,12.45

def vol(B,u0,u1,v0,v1,h0,h1,mat="wall",top=True,cu=None,cv=None):
    c=[T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]
    ref=T(cu if cu is not None else (u0+u1)/2, cv if cv is not None else (v0+v1)/2)
    for i in range(4): B.wall(c[i],c[(i+1)%4],h1,mat,h0,0.0,ref)
    if top: B.g.quad(mat,P(c[0],h1),P(c[3],h1),P(c[2],h1),P(c[1],h1),u=4,v=3)

def facade_windows(B,a,b,ref,coords,L,origin):
    """coords along facade from origin; central+pavilion rhythm."""
    for c in coords:
        t=c/L
        B.window(a,b,t,1.05,0.5,1.35,"accent",trim=True,mullions=0,ref=ref)      # basement square
        B.window(a,b,t,1.15,2.05,4.65,"accent",trim=True,mullions=0,transom=True,ref=ref)  # 1st elongated+transom
        B.arch(a,b,t,1.4,5.35,8.1,"accent",trim=True,ref=ref)                   # 2nd paired arched
        B.rect(a,b,t,0.09,5.35,7.7,"trim",0.10,ref)                             # pair mullion

def pediment(B,a,b,ref,t):
    # triangular pediment on face + 3 lancet arches
    n,L=B.outward(a,b,ref)
    # outline in poly_on_face coords: width 3.6, u frac, height
    B.poly_on_face(a,b,t,4.3,[(-0.5,8.45),(0.5,8.45),(0,10.65)],"trim",0.18,ref)
    B.poly_on_face(a,b,t,3.9,[(-0.5,8.55),(0.5,8.55),(0,10.4)],"wall",0.22,ref)
    for dt in (-0.055,0,0.055):
        # scale dt by facade length approx via t offset caller-independent small
        B.arch(a,b,t+dt*3.6/L*3.6,0.42,8.8,9.7,"accent",trim=False,ref=ref)

def build():
    pts,_=footprint(GERS); B=Builder(pts)
    # main walls + stone basement + stringcourses + cornice
    faces=[(U0,V1,U1,V1),(U1,V1,U1,V0),(U1,V0,U0,V0),(U0,V0,U0,V1)]
    for (u0,v0,u1,v1) in faces:
        a,b,ref=seg(u0,v0,u1,v1)
        B.wall(a,b,EAVE,"wall",0,0,ref)
        B.strip(a,b,0,1.55,"trim",0.10,ref)       # stone rubble basement
        B.strip(a,b,1.55,1.72,"wall",0.16,ref)    # starter header course
        B.strip(a,b,1.9,2.05,"trim",0.12,ref)     # sill stringcourse
        B.strip(a,b,4.85,5.15,"trim",0.13,ref)    # paired stringcourses
        B.strip(a,b,8.28,8.48,"trim",0.15,ref)
        B.dentils(a,b,8.48,ref,spacing=0.5)
        B.strip(a,b,8.62,EAVE,"trim",0.26,ref)    # wooden cornice
    # corner pavilions stepped out (except NW = tower)
    for (cu,cv) in [(U1-1.7,V1-1.7),(U1-1.7,V0+1.7),(U0+1.7,V0+1.7)]:
        vol(B,cu-1.85,cu+1.85,cv-1.85,cv+1.85,0,EAVE-0.15,"wall",top=False)
    # hip roof, ridge along v
    e=[[U0-0.35,V0-0.35],[U1+0.35,V0-0.35],[U1+0.35,V1+0.35],[U0-0.35,V1+0.35]]
    r=[[-2.35,-3.2],[-2.35,5.0]]
    B.g.quad("roof",P(e[0],EAVE),P(e[1],EAVE),P(r[0],12.05),P(r[0],12.05),u=4,v=3) if False else None
    B.g.triangle("roof",P(e[0],EAVE),P(e[1],EAVE),P(r[0],12.05))
    B.g.triangle("roof",P(e[2],EAVE),P(e[3],EAVE),P(r[1],12.05))
    B.g.quad("roof",P(e[1],EAVE),P(e[2],EAVE),P(r[1],12.05),P(r[0],12.05),u=5,v=3)
    B.g.quad("roof",P(e[3],EAVE),P(e[0],EAVE),P(r[0],12.05),P(r[1],12.05),u=5,v=3)
    # terracotta ridge cap
    c=T(-2.35,0.9); B.g.box("trim",[c[0],11.78,-c[1]],[0.32,0.18,8.4],yaw=-TH)
    # chimney + louvred cupola west of ridge
    vol(B,-5.1,-4.2,2.1,3.0,10.2,12.55,"wall",top=False)
    vol(B,-5.25,-4.05,1.95,3.15,12.35,12.65,"trim")
    vol(B,-5.2,-3.9,-2.2,-0.9,10.9,12.15,"trim",top=False)
    for h in (11.25,11.6,11.95):
        a,b,ref=seg(-5.2,-0.9,-3.9,-0.9); B.strip(a,b,h,h+0.12,"accent",0.05,ref)
    cc=[T(-5.45,-2.45),T(-3.65,-2.45),T(-3.65,-0.65),T(-5.45,-0.65)]
    B.g.quad("roof",P(cc[0],12.15),P(cc[1],12.15),P(cc[2],12.15),P(cc[3],12.15))

    # facades: north, south, west, east(main, partly wing)
    # north v=V1, u U0..U1
    a,b,ref=seg(U0,V1,U1,V1); L=U1-U0
    facade_windows(B,a,b,ref,[c-U0 for c in (-6.6,-3.9,-0.8,2.3,5.8)],L,U0)
    pediment(B,a,b,ref,(5.8-U0)/L)
    # south
    a,b,ref=seg(U1,V0,U0,V0)
    facade_windows(B,a,b,ref,[U1-c for c in (5.8,2.3,-0.8,-3.9,-6.6,-10.5)],L,U1)
    pediment(B,a,b,ref,(U1-5.8)/L); pediment(B,a,b,ref,(U1+10.5)/L)
    # west u=U0, v V0..V1
    a,b,ref=seg(U0,V0,U0,V1); Lw=V1-V0
    facade_windows(B,a,b,ref,[c-V0 for c in (-8.9,-4.6,-1.2,2.2,5.6)],Lw,V0)
    pediment(B,a,b,ref,(-8.9-V0)/Lw)
    # east main u=U1, v V1..V0 (north part visible above wing)
    a,b,ref=seg(U1,V1,U1,V0)
    facade_windows(B,a,b,ref,[V1-c for c in (10.7,6.2,2.8)],Lw,V1)
    pediment(B,a,b,ref,(V1-10.7)/Lw)
    # pilaster strips between 2nd arches, north+west (shared springs)
    a,b,ref=seg(U0,V1,U1,V1)
    for u in (-5.25,-2.35,0.75,4.05):
        B.rect(a,b,(u-U0)/L,0.34,5.2,8.2,"wall",0.13,ref)
    a,b,ref=seg(U0,V0,U0,V1)
    for v in (-6.75,-2.9,0.5,3.9):
        B.rect(a,b,(v-V0)/Lw,0.34,5.2,8.2,"wall",0.13,ref)

    # ---- NW tower
    TU0,TU1,TV0,TV1=-12.5,-8.5,8.5,12.72
    vol(B,TU0,TU1,TV0,TV1,0,13.85,"wall",top=False,cu=-2.3,cv=0.9)
    for (u0,v0,u1,v1) in [(TU0,TV1,TU1,TV1),(TU0,TV0,TU0,TV1)]:
        a,b,ref=seg(u0,v0,u1,v1)
        B.strip(a,b,0,1.55,"trim",0.10,ref)
        B.strip(a,b,4.85,5.15,"trim",0.13,ref)
        B.strip(a,b,8.28,8.62,"trim",0.18,ref)
        B.strip(a,b,12.75,13.05,"wall",0.18,ref)   # corbel tiers
        B.strip(a,b,13.15,13.42,"trim",0.28,ref)   # wooden cornice
        B.strip(a,b,13.5,13.85,"wall",0.16,ref)    # frieze band
        # stair bands: 5 rectangular below, 5 arched above (alternate blind=trim)
        for i in range(5):
            t=0.16+i*0.17
            B.window(a,b,t,0.42,2.3,4.3,"accent",trim=True,mullions=0,ref=ref)
            B.arch(a,b,t,0.42,5.45,7.05,"accent" if i%2==0 else "trim",trim=False,ref=ref)
        # two narrow sash above roof
        for t in (0.32,0.68):
            B.window(a,b,t,0.62,10.05,12.15,"accent",trim=True,mullions=0,ref=ref)
        # corner pilasters
        for t in (0.045,0.955):
            B.rect(a,b,t,0.5,8.6,13.4,"wall",0.15,ref)
    # finials on tower corners
    for (u,v) in [(TU0+0.25,TV1-0.25),(TU1-0.25,TV1-0.25),(TU0+0.25,TV0+0.25),(TU1-0.25,TV0+0.25)]:
        p=T(u,v); B.column(p,0.09,13.85,14.35,"trim",seg=8)
        B.g.sphere("trim",[p[0],14.55,-p[1]],0.24,y_scale=1.0,segments=12,rings=8)
    # octagonal drum + dome + cupola + flagpole
    c=T(-10.5,10.61)
    B.g.cylinder("wall",[c[0],13.85,-c[1]],2.18,1.7,segments=8)
    B.g.cylinder("trim",[c[0],15.5,-c[1]],2.34,0.22,segments=8)
    B.g.sphere("roof",[c[0],15.85,-c[1]],2.12,y_scale=0.78,segments=16,rings=10)
    B.g.cylinder("trim",[c[0],17.42,-c[1]],0.95,0.16,segments=12)
    for i in range(6):
        ang=2*math.pi*i/6
        B.g.cylinder("trim",[c[0]+0.78*math.cos(ang),17.55,-c[1]+0.78*math.sin(ang)],0.07,0.85,segments=6)
    B.g.cone("roof",[c[0],18.4,-c[1]],1.18,0.62,segments=12)
    B.g.cylinder("accent",[c[0],18.95,-c[1]],0.035,1.15,segments=6)

    # ---- north enclosed entry porch (1930s) + granite steps
    vol(B,-4.7,0.0,V1,14.35,0,4.75,"wall",top=False)
    vol(B,-4.9,0.2,V1,14.55,4.75,5.05,"trim")  # parapet cap
    a,b,ref=seg(-4.7,14.35,0.0,14.35)
    B.door(a,b,0.5,w=1.5,h0=0.85,h1=3.6,mat="accent",ref=ref,transom_h=0.5)
    for t in (0.16,0.84):
        B.rect(a,b,t,1.15,1.5,3.7,"trim",0.07,ref)   # glass block
        B.rect(a,b,t,0.9,1.7,3.5,"accent",0.10,ref)
    B.steps(a,b,0.5,w=2.6,top=0.85,nsteps=4,ref=ref)
    for (u0,v0,u1,v1) in [(-4.7,V1,-4.7,14.35),(0.0,14.35,0.0,V1)]:
        a,b,ref=seg(u0,v0,u1,v1)
        B.rect(a,b,0.5,1.2,1.5,3.7,"trim",0.07,ref)
    # rear south door + steps
    a,b,ref=seg(U1,V0,U0,V0)
    B.door(a,b,(U1+2.35)/L,w=1.4,h0=0.7,h1=3.3,mat="accent",ref=ref,transom_h=0.45)
    B.steps(a,b,(U1+2.35)/L,w=2.2,top=0.7,nsteps=3,ref=ref)
    # basement passages NE
    a,b,ref=seg(U0,V1,U1,V1)
    B.door(a,b,(6.6-U0)/L,w=0.95,h0=0.1,h1=1.45,mat="accent",ref=ref)

    # ---- east wing (1974, low)
    vol(B,U1,16.05,-9.55,1.02,0,4.25,"wall",top=False,cu=11.8,cv=-4.2)
    vol(B,U1-0.15,16.2,-9.7,1.17,4.25,4.55,"roof",cu=11.8,cv=-4.2)
    a,b,ref=seg(16.05,1.02,16.05,-9.55,cu=11.8,cv=-4.2)
    for t in (0.18,0.42,0.66,0.88):
        B.window(a,b,t,1.5,1.5,3.4,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref=seg(16.05,-9.55,U1,-9.55,cu=11.8,cv=-4.2)
    for t in (0.25,0.55,0.85):
        B.window(a,b,t,1.5,1.5,3.4,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref=seg(U1,1.02,16.05,1.02,cu=11.8,cv=-4.2)
    for t in (0.3,0.7):
        B.window(a,b,t,1.5,1.5,3.4,"accent",trim=True,mullions=1,ref=ref)
    B.door(a,b,0.5,w=1.2,h0=0.15,h1=2.7,mat="accent",ref=ref)
    return B

def main():
    result=write_model(REF,"Ravalli County Courthouse",GERS,build(),
                       [0.52,0.33,0.26,1],[0.40,0.38,0.36,1],[0.15,0.19,0.23,1],
                       EAVE,TOTAL,NOTE,texture="brick")
    out={"ref":REF,"name":"Ravalli County Courthouse","manual":True,"method":"manual-bespoke",
         "script":f"models/montana/ravalli/79001424/sculpt.py","model":f"public/models/montana/{REF}.gltf",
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
           "reviewRenders":REVIEW["renders"],"script":f"models/montana/ravalli/79001424/sculpt.py"},
         "provenanceNote":"Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result["bytes"],result["triangles"])

if __name__=="__main__":
    main()
