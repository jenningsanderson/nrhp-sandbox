#!/usr/bin/env python3
"""Kingfisher Armory (94000279), 301 N. 6th St., Kingfisher.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1936 WPA armory, red brick cast-concrete detailing, 138x125ft, main entrance west, east barrel-roof drill hall + flat-roof two-story west offices/garage, stepped/castellated parapets all sides, corner/pilasters with stepped concrete caps, narrow vertical steel multiple-light windows, west 3 bays (central compound segmental-arch recessed entry + 3 strip windows above, flanking bays 2 vehicle doors + triplet windows), south admin triplets + drill-hall first-floor windows/central overhead door, east sealed double doors + paired windows, north drill small windows + office triplets. Photo 1 (west/south) viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 1559.0m2, margin 65.5 over 1369.2m2 neighbour 15.5m east; footprint 41.9x37.2m vs nomination 138x125ft (42.1x38.1m) - excellent fit. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 41.9m at 0deg, v depth 37.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000279"; NAME="Kingfisher Armory"; GERS="7fc0c683-3822-40b0-855e-844ba9fbb040"
ANG=0; EAVE=7.6; TOTAL=10.3; W=41.9; D=37.2
WALL=[0.48, 0.22, 0.18, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.16, 0.16, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-97.93096870,35.86341195)
FOOTPRINTS=[
 {'gersId': '7fc0c683-3822-40b0-855e-844ba9fbb040', 'version': 4, 'outline': [[-97.9312021, 35.8635791], [-97.9311993, 35.8632422], [-97.9307353, 35.8632448], [-97.9307381, 35.8635817], [-97.9312021, 35.8635791]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000db5db1d0987b58c02b018cc289ee4140b8e3f2c4987b58c078c36cb87eee4140e5aeca2a917b58c095383cce7eee414009298936917b58c048765bd889ee4140db5db1d0987b58c02b018cc289ee4140",-97.93096870,35.86341195)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    # west flat-roof office/garage section (u -W2..-4) and east barrel-roof drill hall
    s.box(-W2,-4.0,-D2,D2,EAVE-0.12,EAVE,mat='roof')
    for i in range(15):  # stage5: raised barrel roof, finer arc strips, ridge along u
        import math as _m
        v0=-D2+ (2*D2)*i/15; v1=-D2+(2*D2)*(i+1)/15
        h0=EAVE+(TOTAL-EAVE)*_m.cos(_m.pi*(v0/(2*D2))); h1=EAVE+(TOTAL-EAVE)*_m.cos(_m.pi*(v1/(2*D2)))
        s.roof_shed_v(-4.0,W2,v0,v1,h0,h1,over=0.06)
    s.box(-4.0,W2,-D2-0.18,-D2+0.25,7.55,8.45,mat='wall'); s.box(-4.0,W2,D2-0.25,D2+0.18,7.55,8.45,mat='wall')  # parapets conceal barrel springing, close SE gap
    s.B.poly(s.T(W2,-D2),s.T(W2,D2),0.5,2*D2,[(-0.5,7.55),(-0.34,9.35),(-0.17,10.05),(0,10.3),(0.17,10.05),(0.34,9.35),(0.5,7.55)],'wall',0.12)  # east barrel end wall
    Wf=((-W2,-D2),(-W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,D2),(W2,-D2)); Nf=((-W2,D2),(W2,D2))
    # west front: central arched entry, vehicle doors, upper triplets + strip windows
    s.win(Wf,0.5,3.15,0.05,4.15,'arch',mat='trim'); s.win(Wf,0.5,2.45,0.05,3.85,'arch')  # stage5: compound segmental-arch recess
    for t in (0.14,0.30,0.70,0.86): s.win(Wf,t,3.4,0.1,3.5,'door')
    for t in (0.16,0.22,0.28,0.72,0.78,0.84): s.win(Wf,t,0.85,4.6,6.9)
    for t in (0.46,0.5,0.54): s.win(Wf,t,0.6,4.4,7.1)
    # south: admin (west) triplets both floors; drill hall first-floor only + overhead door
    for t in (0.80,0.86,0.92,0.95):
        s.win(Sf,t,0.85,4.6,6.9); s.win(Sf,t,0.85,1.3,3.9)
    s.win(Sf,0.38,3.6,0.1,3.6,'door')
    for t in (0.07,0.14,0.20,0.26,0.46,0.52,0.58,0.64): s.win(Sf,t,0.82,1.2,4.65)  # stage5: denser tall narrow south drill-hall windows
    for t in (0.68,0.73): s.win(Sf,t,1.0,0.1,2.8,'door')
    # east drill hall: sealed central doors + paired windows; north: office triplets, drill small windows
    s.win(Ef,0.46,1.4,0.1,3.2,'door'); s.win(Ef,0.54,1.4,0.1,3.2,'door')
    for t in (0.18,0.26,0.74,0.82): s.win(Ef,t,0.95,1.5,4.4)
    for t in (0.10,0.15,0.20,0.28,0.33,0.38):
        s.win(Nf,t,0.85,4.6,6.9); s.win(Nf,t,0.85,1.3,3.9)
    s.win(Nf,0.70,0.65,2.6,3.25)
    for t in (0.52,0.90): s.win(Nf,t,0.9,1.5,4.2)
    # stepped parapets + corner/pilaster caps (cast concrete = trim)
    s.band(-W2,W2,-D2,D2,7.35,7.62,mat='trim',off=0.07)  # stage5: cast-concrete trim band narrowed
    for u,v in ((-W2,-D2),(-W2,D2),(W2,-D2),(W2,D2)):  # stepped corner caps, shrunk
        s.box(u-0.58,u+0.58,v-0.58,v+0.58,7.6,8.45,mat='wall')
        s.box(u-0.4,u+0.4,v-0.4,v+0.4,8.45,8.82,mat='trim')
    for v in (-12.4,0,12.4):  # west pilasters
        s.box(-W2-0.28,-W2,v-0.55,v+0.55,0,7.6,mat='wall')
        s.box(-W2-0.3,-W2,v-0.34,v+0.34,7.6,8.15,mat='trim')
    for u in (-14.0,-4.0,8.0):  # south pilasters
        s.box(u-0.65,u+0.65,-D2-0.28,-D2,0,7.6,mat='wall')
        s.box(u-0.42,u+0.42,-D2-0.3,-D2,7.6,8.15,mat='trim')
    # stepped central entrance bay parapet, west
    s.box(-W2-0.35,-W2,-3.4,3.4,7.6,8.55,mat='wall')
    s.box(-W2-0.42,-W2,-2.2,2.2,8.55,9.25,mat='trim')
    s.box(-W2-1.4,-W2,-2.6,2.6,0,0.22,mat='trim')  # concrete entrance slab
    # castellations on SE drill-hall parapet
    for i in range(7):
        u=6.0+i*2.2; s.box(u,u+1.1,-D2-0.22,-D2,7.65,8.25,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.4m barrel crown from two-story photo proportion; Overture height 5.11m is ML mean, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
