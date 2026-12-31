#!/usr/bin/env python3
"""Cotton County Courthouse (84002990), 301 N. Broadway, Walters.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1926 three-story rectangular shaped-stone-block courthouse, rusticated ground floor separated by water table, plain pilasters alternating with paired 1/1 wood window bays, four doorways with small lintel on console brackets and beveled-glass transom over double wood doors, flat roof, cornice and low parapet on four facades, overlapping rectangular/diamond plaques between 2nd/3rd story windows. Photo 1 (front and north side, facing SE) viewed.
MATCH: ASSUMPTIVE identity_held: nearest 21.7m score 18.3 (<=25m, east of NRHP point at 301 N Broadway), no other candidate within 276m; 13.8x15.9m L footprint smaller than photo suggests, flagged too-small risk. Wrong-nearest check: no competing footprint exists in fetch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002990"; NAME='Cotton County Courthouse'; GERS="8f18eecc-4d55-4f41-9e35-97526762dee2"
ANG=0; EAVE=11.0; TOTAL=11.8
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.4, 0.39, 0.37, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-98.30731733,34.36084633)
FOOTPRINTS=[
 {'gersId': '8f18eecc-4d55-4f41-9e35-97526762dee2', 'version': 4, 'outline': [[-98.307236, 34.360786], [-98.307236, 34.36093], [-98.307386, 34.36093], [-98.307386, 34.360823], [-98.30733, 34.360823], [-98.30733, 34.360786], [-98.307236, 34.360786]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d9092fc1a99358c0656d533c2e2e4140d9092fc1a99358c0991249f4322e4140e34f5436ac9358c0991249f4322e4140e34f5436ac9358c08352b4722f2e414019c5724bab9358c08352b4722f2e414019c5724bab9358c0656d533c2e2e4140d9092fc1a99358c0656d533c2e2e4140",-98.30731733,34.36084633)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-6.3,7.5,-2.6,9.2,0,11.0); s.walls(-1.2,7.5,-6.7,-2.6,0,11.0)
    s.box(-6.5,7.7,-2.8,9.4,11.0,11.35,mat='roof'); s.box(-1.4,7.7,-6.9,-2.6,11.0,11.35,mat='roof')
    s.band(-6.3,7.5,-2.6,9.2,10.5,11.05,mat='trim',off=0.22)  # stage5: cornice
    s.band(-6.3,7.5,-2.6,9.2,11.3,11.85,mat='wall',off=0.08); s.band(-1.2,7.5,-6.7,-2.6,11.3,11.85,mat='wall',off=0.08)  # low parapet, four facades
    # openings/features
    for seg,ts in (((-6.3,9.2),(-6.3,-2.6)),(0.16,0.38,0.62,0.84)),(((7.5,-6.7),(7.5,9.2)),(0.16,0.38,0.62,0.84)),(((-6.3,9.2),(7.5,9.2)),(0.18,0.5,0.82)),(((7.5,-6.7),(-1.2,-6.7)),(0.18,0.5,0.82)):
        for t in ts:  # stage5: regular paired 1/1 sash bays between pilasters
            for dt in (-0.045,0.045):
                for h0,h1 in ((1.05,3.0),(4.4,6.9),(7.9,10.15)):
                    if h0<4 and seg[0][1]==9.2 and seg[1][1]==9.2: continue
                    s.win(seg,t+dt,0.78,h0,h1)
    s.win(((-6.3,9.2),(-6.3,-2.6)),0.5,1.9,0.25,3.4,'door'); s.win(((-6.3,9.2),(7.5,9.2)),0.5,1.9,0.25,3.4,'door')
    s.win(((7.5,-6.7),(-1.2,-6.7)),0.5,1.9,0.25,3.4,'door'); s.win(((7.5,-6.7),(7.5,9.2)),0.5,1.9,0.25,3.4,'door')
    # materials/refinement
    s.band(-6.3,7.5,-2.6,9.2,3.5,3.95,mat='trim',off=0.18); s.band(-1.2,7.5,-6.7,-2.6,3.5,3.95,mat='trim',off=0.18)  # water table
    s.band(-6.3,7.5,-2.6,9.2,0,3.5,mat='wall',off=0.09); s.band(-1.2,7.5,-6.7,-2.6,0,3.5,mat='wall',off=0.09)  # rusticated ground floor in stone, not black
    for u in (-5.4,-1.8,1.8,5.4): s.box(u-0.38,u+0.38,9.2,9.48,3.95,10.55,mat='trim')
    for u in (0.2,3.15,6.1): s.box(u-0.38,u+0.38,-6.98,-6.7,3.95,10.55,mat='trim')  # south pilasters only where south wall exists (no floater)
    for v in (-1.0,3.3,7.6): s.box(-6.58,-6.3,v-0.38,v+0.38,3.95,10.55,mat='trim'); s.box(7.5,7.78,v-0.38,v+0.38,3.95,10.55,mat='trim')
    for u in (-3.6,0.6,4.2): s.box(u-0.6,u+0.6,9.2,9.42,7.15,7.7,mat='trim')  # plaques between 2nd/3rd floors
    for u,v,du,dv in ((0.6,9.2,1.5,0.3),(3.15,-6.7,1.5,0.3),(-6.3,3.3,0.3,1.5),(7.5,1.25,0.3,1.5)): s.box(u-du,u+du,v-dv,v+dv,3.55,3.95,mat='trim')  # bracketed doorway lintels
    # stage5: unevidenced chimney removed
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.8m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
