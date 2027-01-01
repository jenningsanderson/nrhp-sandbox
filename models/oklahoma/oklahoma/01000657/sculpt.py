#!/usr/bin/env python3
"""The "Y" Chapel of Song (01000657), 100 N. University; on the campus of the University of Central Oklahoma, Edmond. Evidence: NPS nomination Section 7 read; Photos PDF contact sheet viewed. A-frame chapel with asphalt-shingle roof ending about 3 ft above grade, red-clay brick piers/buttresses, five stained-glass windows in a wall dormer on each side, narthex stained glass and rose window; nomination photos viewed. MATCH: score 50.9, margin 32.2 over next coordinator candidate, dist 3.4 m, area 237.2 m2; GERS 7cc48811-1f37-40d2-be5e-33068081f9e3 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=17.2 m D=16.1 m at 85.0 deg, footprint fill 0.70. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='01000657'; NAME='The "Y" Chapel of Song'; GERS='7cc48811-1f37-40d2-be5e-33068081f9e3'
ANG=85.006; EAVE=1.0; TOTAL=10.5; W=17.219; D=16.068; CU=0.544; CV=1.145; PX=-6.492; PY=-11.114; BAYS=5; FLOORS=1
WALL=[0.62, 0.38, 0.28, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.25, 0.42, 0.52, 1]; TEXTURE='brick'
ANCHOR=(-97.47354082,35.65549840)
FOOTPRINTS=[{'gersId':'7cc48811-1f37-40d2-be5e-33068081f9e3','version':2,'outline':[[-97.4734483, 35.6555816], [-97.4736414, 35.6555968], [-97.4736521, 35.6554966], [-97.4735207, 35.6554835], [-97.473518, 35.6554203], [-97.4734644, 35.6554116], [-97.4734483, 35.6555816]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000323619fa4c5e58c0ffed0d19ead3414007c20424505e58c05eae8f98ead34140a1cbe550505e58c0d1d10550e7d34140a81ec4294e5e58c0a8c821e2e6d341404f04711e4e5e58c038d1f8cfe4d341407f74a03d4d5e58c0a3b5fd86e4d34140323619fa4c5e58c0ffed0d19ead34140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.walls(X0,X1,Y0,Y1,0,1.0);s.roof_gable(X0,X1,Y0,Y1,1.0,TOTAL,axis='u',over=.25)
    row(F,5,1.4,5.8,1.15,'arch');row(Bk,5,1.4,5.8,1.15,'arch');s.win(Rt,.5,1.7,6.2,7.9,'disc');s.win(Rt,.5,1.5,.2,3.0,'door');s.win(Lf,.5,1.3,.2,2.8,'door')
    [s.box(X0+W*i/5-.28,X0+W*i/5+.28,Y1-.15,Y1+.35,0,3.2,mat='wall') for i in range(6)];[s.box(X0+W*i/5-.28,X0+W*i/5+.28,Y0-.35,Y0+.15,0,3.2,mat='wall') for i in range(6)];s.steps(Rt,.5,w=2.4,top=.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 1.0 m/total 10.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF contact sheet viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
