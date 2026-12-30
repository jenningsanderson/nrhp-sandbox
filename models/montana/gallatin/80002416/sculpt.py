#!/usr/bin/env python3
"""MANUAL bespoke: Barnett, R. T., and Company Building (80002416), Bozeman 1889-90.
Read S7 + Photos pp.1,7,9,11,13,27,29,31 (captions 2,8,14,28,30,32).
Evidence: 2-story (+basement) brick/decorative-stone commercial, 32 ft high
(9.75m), 30 ft wide (9.14m), 125 ft deep (38.1m), attached, north side of Main
St, rectangular running-bond brick; west bay stressed: corbelled out each floor,
Victorian-Gothic entrance (white limestone base, pink brick pilasters, carved
limestone capitals, cut-stone arch w/ trapezoidal voussoirs, pointed hood
moulding, gray keystone) rising to PAIRED ONION DOMES on square brick plinths
above cornice; east oriel tower half-round moulded brick topped by cut-limestone
onion dome + weathervane; 4 second-floor bays (stair bay stained-glass lunette
over 1/1 sash; central arched window w/ lunette; flanking sash w/ pointed
relieving arches), projecting brick pilasters on limestone footings; corbelled
frieze + square inset panels, limestone coping on open brick parapet panels;
ground plate glass between 2 cast-iron columns, inset entry left of display
windows, retractable awning; 5 windows east party wall, 3 rear (later bricked);
1891 low gable grafted on rear of flat roof. Domes/oriel removed after 1929
earthquake, restoration (1980, nomination era) reconstructing them - modelled
in restored/original form as photos pp.7/29 show.
FOOTPRINT FLAG (MAJOR): Overture polygon 30.5x11.6m is a merged/truncated row
segment (adjoining structure west, party wall removed 1962; depth truncated)
vs nominated 9.14x38.1m. Model is evidence form anchored on south Main St
frontage at the EAST end of the polygon (adjoining building was west), extending
38.1m north beyond the truncated footprint; west ~21m of polygon left empty.
Heights: cornice 9.75m from text 32 ft; onion domes to ~12.4m by photo.
Local: u west->east 0..9.14, v south(front)->north 0..38.1.
Materials: wall=pink/red brick, roof=gray (rear gable/awning), trim=white
limestone, accent=glass/cast iron."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'5f93691a-b6e9-44c1-8f86-0599b0bdd439','version':1,
  'outline':[[-111.0377387,45.6783461],[-111.0373465,45.6783463],[-111.0373466,45.6784509],[-111.0376554,45.6784507],[-111.0377389,45.6784506],[-111.0377387,45.6783461]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002416", "5f93691a-b6e9-44c1-8f86-0599b0bdd439"
ORIGIN=(6.16,-5.8); EU=(1.0,0.0); EV=(0.0,1.0)
def T(u,v): return [ORIGIN[0]+u, ORIGIN[1]+v]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
CORNICE, TOTAL = 9.75, 12.4
def build():
    corners=[T(0,0),T(9.14,0),T(9.14,38.1),T(0,38.1)]
    B=Builder(corners); g=B.g
    def box_uv(u,v,w,d,h0,h1,mat="wall"):
        c=T(u,v); g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d])
    # main walls
    faces={"front":S(0,0,9.14,0),"east":S(9.14,0,9.14,38.1),
           "rear":S(9.14,38.1,0,38.1),"west":S(0,38.1,0,0)}
    for seg in faces.values():
        B.wall(seg[0],seg[1],CORNICE,"wall",0,0)
        B.strip(seg[0],seg[1],0,0.55,"trim",0.07)   # limestone base
    # flat roof front portion + 1891 low gable rear
    a,b,c,d=T(0,0),T(9.14,0),T(9.14,22),T(0,22)
    g.quad("roof",P(a,9.45),P(b,9.45),P(c,9.45),P(d,9.45),u=3,v=6,normal=[0,1,0])
    B.roof_quad("roof",(T(-0.2,22),9.45),(T(-0.2,38.3),9.45),(T(4.57,38.3),10.35),(T(4.57,22),10.35))
    B.roof_quad("roof",(T(9.34,38.3),9.45),(T(9.34,22),9.45),(T(4.57,22),10.35),(T(4.57,38.3),10.35))
    g.triangle("wall",P(T(9.14,38.1),9.45),P(T(0,38.1),9.45),P(T(4.57,38.1),10.35))
    # ---- front facade
    f=faces["front"]
    def at(u): return u/9.14
    # west bay corbelled projection (stepped strips each floor)
    for h0,h1,off in [(0,4.6,0.22),(4.6,4.95,0.38),(4.95,8.6,0.30),(8.6,9.0,0.44)]:
        seg=S(0,-off,2.35,-off); B.wall(seg[0],seg[1],h1,"wall",h0,0)
    # frieze: corbelled band + square inset panels + limestone coping/open parapet
    B.strip(f[0],f[1],8.55,8.95,"wall",0.20)
    for i in range(7):
        B.rect(f[0],f[1],(i+0.5)/7,0.55,8.98,9.42,mat="accent",trim=False,mullions=0)
    B.strip(f[0],f[1],9.42,CORNICE,"trim",0.26)
    # pilasters between upper bays on limestone footings
    for u in (2.45,4.65,6.85,8.85):
        B.rect(f[0],f[1],at(u),0.42,4.95,8.55,mat="wall",trim=False,mullions=0)
        B.rect(f[0],f[1],at(u),0.58,4.75,4.98,mat="trim",trim=False,mullions=0)
        B.rect(f[0],f[1],at(u),0.58,8.32,8.58,mat="trim",trim=False,mullions=0)
    B.strip(f[0],f[1],4.62,4.92,"trim",0.16)   # sill band over storefront
    # upper windows: west stair bay (lunette+sash), central arched, flanking sash+pointed arch
    seg=S(0,-0.30,2.35,-0.30)
    B.rect(seg[0],seg[1],0.5,1.05,5.35,7.55,mullions=0)
    B.arch(seg[0],seg[1],0.5,1.05,7.62,8.45,mat="accent")   # stained-glass lunette
    B.arch(f[0],f[1],at(5.75),1.25,5.3,8.35,keystone=True) # central arched
    for u in (3.55,7.85):
        B.rect(f[0],f[1],at(u),1.1,5.35,7.6,mullions=0)
        B.gothic(f[0],f[1],at(u),1.1,7.68,8.42)             # pointed relieving arch
    # ground: Gothic entrance in west bay (limestone arch, pink pilasters)
    B.gothic(seg[0],seg[1],0.5,1.55,0.55,4.35,mat="accent")
    B.door(seg[0],seg[1],0.5,w=1.25,h0=0.1,h1=3.15,double=True,transom=False)
    for du in (-0.95,0.95):
        B.rect(seg[0],seg[1],0.5+du/2.35,0.34,0.55,3.6,mat="wall",trim=False,mullions=0)
        B.rect(seg[0],seg[1],0.5+du/2.35,0.46,3.6,3.95,mat="trim",trim=False,mullions=0)
    B.rect(seg[0],seg[1],0.5,0.3,4.05,4.55,mat="trim",trim=False,mullions=0)  # keystone
    # inset entry + plate-glass display windows + cast-iron columns
    B.door(f[0],f[1],at(2.95),w=1.1,h0=0.1,h1=3.3,transom=True)
    for u in (4.6,6.35,8.05):
        B.rect(f[0],f[1],at(u),1.55,0.65,3.85,mullions=0)
    for u in (3.75,5.5,7.25,8.85):
        c=T(u,-0.12); B.column(c[0],c[1],0.1,4.35,r=0.09,mat="accent",square=True)
    B.strip(f[0],f[1],3.95,4.35,"accent",0.14)  # lintel beam
    # retractable awning over display windows
    B.roof_quad("roof",(T(2.6,-1.55),3.35),(T(9.0,-1.55),3.35),(T(9.0,0),3.95),(T(2.6,0),3.95))
    # ---- paired onion domes west + oriel tower east
    def onion(u,v,base_r,plinth_h,dome_top):
        box_uv(u,v,base_r*2.1,base_r*2.1,CORNICE-0.15,plinth_h,"wall")
        box_uv(u,v,base_r*2.3,base_r*2.3,plinth_h-0.14,plinth_h,"trim")
        c=T(u,v)
        g.cylinder("wall",[c[0],plinth_h,-c[1]],base_r*0.82,0.55,segments=14)
        # onion: sphere squashed + cone tip + finial
        g.sphere("trim",[c[0],plinth_h+0.95,-c[1]],base_r,y_scale=1.25,segments=18,rings=12)
        g.cone("trim",[c[0],dome_top-0.75,-c[1]],base_r*0.42,0.85,segments=12)
        g.cylinder("accent",[c[0],dome_top,-c[1]],0.035,0.45,segments=6)
    onion(0.62,0.15,0.62,10.7,TOTAL-0.3)
    onion(1.95,0.15,0.62,10.7,TOTAL-0.3)
    # oriel: half-round moulded brick turret at east front corner, upper floor
    c=T(8.95,-0.05)
    g.cylinder("wall",[c[0],4.55,-c[1]],0.85,4.35,segments=18)
    g.cylinder("trim",[c[0],4.35,-c[1]],0.95,0.28,segments=18)   # corbel base
    g.cylinder("trim",[c[0],8.85,-c[1]],0.97,0.30,segments=18)   # cap ring
    for ang in (-0.7,0,0.7):  # oriel windows facing street-ish
        wx=c[0]+0.86*math.sin(ang); wy=c[1]-0.86*math.cos(ang)
        box_uv(wx-ORIGIN[0],wy-ORIGIN[1],0.42,0.1,5.5,7.9,"accent")
    onion(8.95,0.1,0.72,10.5,TOTAL)
    # ---- party/rear walls: east 5 upper windows (bricked panels), rear 3, west plain
    east=faces["east"]
    for i in range(5):
        t=0.12+i*0.19
        B.rect(east[0],east[1],t,1.1,5.4,7.7,mat="roof",trim=False,mullions=0)
        B.rect(east[0],east[1],t,1.1,1.6,3.9,mullions=0)
    rear=faces["rear"]
    for t in (0.25,0.5,0.75):
        B.rect(rear[0],rear[1],t,1.1,5.4,7.7,mullions=0)
        B.rect(rear[0],rear[1],t,1.1,1.6,3.9,mullions=0)
    B.door(rear[0],rear[1],0.5,w=1.2,h0=0.1,h1=3.0,transom=False)
    west=faces["west"]
    for t in (0.3,0.55,0.8):
        B.rect(west[0],west[1],t,1.0,5.6,7.6,mat="roof",trim=False,mullions=0)
    # four brick flues along east party wall (text)
    for v in (8,16,24,32):
        box_uv(8.75,v,0.65,0.65,9.2,10.7,"wall")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Barnett, R. T., and Company Building",GERS,B,
      [0.62,0.38,0.32,1],[0.36,0.35,0.34,1],[0.18,0.22,0.26,1],CORNICE,TOTAL,
      "Manual bespoke from S7+Photos pp.1,7,9,11,13,27,29,31 viewed. 2-story pink-brick/limestone Victorian Gothic commercial 30x125ft, cornice 32ft/9.75m, paired onion domes west + oriel onion tower east (restored form), Gothic entrance, 4 upper bays, plate glass/cast-iron columns, rear low gable. MAJOR footprint mismatch: Overture 30.5x11.6m merged/truncated row; model evidence 9.14x38.1m anchored Main St frontage east end. No generator, no photo textures.",
      texture="brick")
