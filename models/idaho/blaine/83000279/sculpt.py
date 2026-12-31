#!/usr/bin/env python3
"""Fox, J. C., Building (83000279), S. Main St., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Two-story rectangular brick commercial building, flat roof, four symmetrical vertical bays, recessed entries either side of facade, common-bond brick, decorative geometric brick cornice panels, Chicago-style second-story windows with fixed transoms, 1970s shingled awning over remodeled display windows. Photo: view from east, JC FOX lettering (not modelled).
MATCH: Point-in-footprint score 90 area 857m2 merged block outline; historic store modelled as 16m facade-width scale inset at Main St frontage, depth to rear lot line, neighbouring merged mass not modelled. Merged-footprint flag.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -61deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000279"; NAME='Fox, J. C., Building'; GERS="7562de63-97e3-4651-a48a-134747b7d9ed"
ANG=-61; EAVE=7.6; TOTAL=8.3
x0,x1,y0,y1=(-8, 8, -12, 12)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.31510698333334,43.5187842)
FOOTPRINTS=[
 {'gersId': '7562de63-97e3-4651-a48a-134747b7d9ed', 'version': 1, 'outline': [[-114.3151272, 43.5190166], [-114.3153785, 43.518918], [-114.3151731, 43.5186503], [-114.3151167, 43.5186452], [-114.314933, 43.518715], [-114.3149134, 43.5187601], [-114.3151272, 43.5190166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002085460b2b945cc0628acd226fc2454023d74d292f945cc022a7afe76bc245400d45cbcb2b945cc0c1470e2263c245401a3b3cdf2a945cc01b1d46f762c2454098dbbddc27945cc0ea78cc4065c245409e84888a27945cc01ffc1fbb66c245402085460b2b945cc0628acd226fc24540",-114.31510698333334,43.5187842)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.band(x0,x1,y0,y1,EAVE-0.4,EAVE+0.3,mat='wall')
    s.roof_shed_v(x0+0.4,x1-0.4,y0+0.4,y1-0.4,EAVE-0.35,EAVE-0.1)
    F=((-8,12),(8,12))
    # four symmetrical bays legible: piers, Chicago windows w/ transoms, recessed entries
    for u in (-8,-4,0,4,8): s.box(u-0.34,u+0.34,y1-0.08,y1+0.3,0,EAVE+0.3,mat='trim')
    for t in (0.125,0.375,0.625,0.875):
     s.win(F,t,2.75,4.45,6.55)  # Chicago-style second-story windows
     s.win(F,t,2.75,6.62,7.15)  # fixed transom row
    for t in (0.125,0.875):  # recessed entries either side, dark inset + door seated
     s.box(-8+16*t-1.05,-8+16*t+1.05,y1-0.05,y1+0.22,0.1,3.25,mat='accent')
     s.win(F,t,1.35,0.15,3.05,'door')
    for t in (0.375,0.625): s.win(F,t,2.85,0.65,3.2)  # display windows
    s.roof_shed_v(-8,8,12,14.1,3.75,3.3,over=0.08)  # awning seated below upper bays, not obscuring them
    for u in (-7.6,7.6): s.column(u,13.85,0,3.32,0.09,mat='roof')
    s.band(x0,x1,y0,y1,3.55,3.9,mat='trim',off=0.1)
    for i in range(8):  # geometric brick cornice panels, alternating seated blocks
     u=-7+i*2; s.box(u-0.62,u+0.62,y1-0.15,y1+0.28,EAVE-0.08,EAVE+0.5,mat='trim' if i%2 else 'wall')
    for seg in (((-8,12),(-8,-12)),((8,-12),(8,12))):
     for h in (1.2,4.6):
      for t in (0.16,0.38,0.62,0.86): s.win(seg,t,1.15,h,h+1.9)
    for t in (0.25,0.5,0.75): s.win(((8,-12),(-8,-12)),t,1.15,4.6,6.5)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
