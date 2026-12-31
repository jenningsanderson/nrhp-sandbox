#!/usr/bin/env python3
"""Oakland School (16000373), NW. corner of Fern & N. 8th Sts., Oakland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1930 Oakland School: 1-story red blend brick Classical Revival, 5500sqft, precast stone capped pilasters, arched double-door entrances with basket-weave brick infill repeated at parapet/frieze, shallow roof concealed by parapet S/N, ridge 20.5ft + parapet ~2ft, multi-light steel windows with precast sills (now covered). Facade 3 parts: center 37ft, sides 23ft each, entrances at either end of center section flanked by pilasters, inner pilasters rise above tall windows, gabled parapet over center. South (Fern St) primary facade.
MATCH: score 90 point-in-footprint area 528.5m2 vs nomination 511m2; footprint 25.9x20.4m vs facade 83ft=25.3m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1.5deg from east; model rect u[-13,13] v[-10.2,10.2] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000373"; NAME='Oakland School'; GERS="e2371017-0ef9-4498-9f63-27bee9016a17"
ANG=1.5; EAVE=5.6; TOTAL=6.9
U0,U1,V0,V1=-13,13,-10.2,10.2
WALL=[0.6, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.79448860,34.10241725)
FOOTPRINTS=[
 {'gersId': 'e2371017-0ef9-4498-9f63-27bee9016a17', 'version': 4, 'outline': [[-96.7943449, 34.1023283], [-96.7943509, 34.1025125], [-96.7946323, 34.1025062], [-96.7946263, 34.102322], [-96.7943449, 34.1023283]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a4cffd8bd63258c047fafe17190d4140154328a5d63258c032772d211f0d414019366f41db3258c0915154ec1e0d4140a8c24428db3258c0a6d425e3180d4140a4cffd8bd63258c047fafe17190d4140",-96.79448860,34.10241725)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,5.2,6.25,axis='u',over=0.25)  # shallow roof behind parapet
    [s.win(Bk,t,1.7,1.6,4.9) for t in (0.10,0.20,0.80,0.90)]  # south classroom windows
    [s.win(Bk,t,1.9,1.8,5.2) for t in (0.42,0.58)]  # tall center windows
    s.win(Bk,0.30,2.0,0.2,3.4,'arch'); s.win(Bk,0.70,2.0,0.2,3.4,'arch')  # arched double entrances
    [s.win(F,t,1.7,1.6,4.9) for t in (0.12,0.28,0.44,0.56,0.72,0.88)]
    [s.win(Lf,t,1.6,1.6,4.9) for t in (0.25,0.5,0.75)]
    [s.win(Rt,t,1.6,1.6,4.9) for t in (0.25,0.5,0.75)]
    s.box(-5.7,5.7,V0-0.25,V0+0.15,EAVE,TOTAL-0.7,mat='wall')  # center parapet
    s.pyramid(0,V0,5.9,0.55,TOTAL-0.7,TOTAL,mat='wall')  # gabled parapet cap
    [s.box(u-0.4,u+0.4,V0-0.3,V0+0.1,0,6.2,mat='wall') for u in (-12.6,-7.6,-3.4,3.4,7.6,12.6)]  # pilasters S
    [s.box(u-0.55,u+0.55,V0-0.38,V0+0.05,6.2,6.5,mat='trim') for u in (-12.6,-7.6,-3.4,3.4,7.6,12.6)]  # precast caps
    s.band(U0,U1,V0,V1,5.15,5.6,mat='accent',off=0.08)  # basket-weave frieze band simplified
    s.steps(Bk,0.30,w=2.6,top=0.45,n=2); s.steps(Bk,0.70,w=2.6,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.9m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
