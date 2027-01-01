#!/usr/bin/env python3
"""Corey House/Hotel (82001495), N. Main at 2nd St., Grove.
Evidence read/viewed: Corey House 1899 (28x39ft) and Corey Hotel 1909 (approx 21x36ft), three feet to the south, both two-story frame, lapsiding, gingerbreaded porch ties them together on east, stairs faced center front door in both, original COREY HOTEL sign. Photos 1-4 viewed: front (E) from NE, narrow passage between structures, steep gable roofs with front cross-gable dormers, east porch on turned posts, chimneys.
MATCH: nearest cand0 15.8m score24.2 (<=25m, N Main at 2nd) 12.1x8.8m=house; cand1 22.2m score17.8 10.9x8.2m immediately south=hotel; both modelled as one property, primary GERS house, identity_held. Cand2 1196m2 rejected as merged block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001495"; NAME='Corey House/Hotel'; GERS="8279bb7e-b919-4c0d-8eb8-210ea018a9dc"
ANG=0; EAVE=5.4; TOTAL=8.8
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-94.76960355,36.59416630)
FOOTPRINTS=[{'gersId': '8279bb7e-b919-4c0d-8eb8-210ea018a9dc', 'version': 4, 'outline': [[-94.769673, 36.5942041], [-94.7696693, 36.5941245], [-94.7695341, 36.5941285], [-94.7695378, 36.5942081], [-94.769673, 36.5942041]]}, {'gersId': '90aedc57-45db-4f21-90a2-5590faadc357', 'version': 4, 'outline': [[-94.7696588, 36.5940454], [-94.7695369, 36.5940427], [-94.7695343, 36.5941167], [-94.7696562, 36.5941195], [-94.7696588, 36.5940454]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004fe78a5242b157c0165344e10e4c42400e0f064342b157c04da088450c4c4240092af40b40b157c08e8f16670c4c42404a02791b40b157c05842d2020f4c42404fe78a5242b157c0165344e10e4c4240",-94.76960355,36.59416630)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-4.4,4.4,0,5.4); s.roof_gable(-6.1,6.1,-4.4,4.4,5.4,8.8,axis='u',over=0.35)  # Corey House (north)
    s.walls(-5.5,5.5,-13.8,-5.0,0,5.2); s.roof_gable(-5.5,5.5,-13.8,-5.0,5.2,8.3,axis='u',over=0.35)  # Corey Hotel (south, offset -9.4m)
    for (u0,v0,v1) in ((6.1,-4.4,4.4),(5.5,-13.8,-5.0)):  # east fronts
        seg=((u0,v0),(u0,v1)); s.win(seg,0.5,1.2,0.25,2.6,'door')
        for t in (0.18,0.82): s.win(seg,t,1.05,1.1,2.9); s.win(seg,t,1.05,3.6,5.1)
        s.win(seg,0.5,1.05,3.6,5.1)
    for seg in (((6.1,4.4),(-6.1,4.4)),((-6.1,-4.4),(6.1,-4.4)),((5.5,-5.0),(-5.5,-5.0)),((-5.5,-13.8),(5.5,-13.8))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.0,1.1,2.9); s.win(seg,t,1.0,3.6,5.1)
    s.walls(4.2,6.6,-1.7,1.7,5.0,6.4); s.roof_gable(4.2,6.6,-1.7,1.7,6.4,7.9,axis='u',over=0.2); s.walls(3.8,6.0,-11.1,-7.7,4.8,6.2); s.roof_gable(3.8,6.0,-11.1,-7.7,6.2,7.6,axis='u',over=0.2)  # front cross-gable dormers with walls
    s.roof_shed_u(6.0,7.7,-13.6,4.2,3.15,3.55,over=0.15)  # gingerbread east porch tying house+hotel
    for v in (-13.2,-10.5,-7.8,-5.2,-2.6,0.2,2.8,4.0): s.column(7.45,v,0,3.2,0.09,mat='trim')
    s.chimney(-2.5,0,7.2,9.2,0.65); s.chimney(-2.0,-9.4,6.8,8.7,0.65)
    s.box(5.5,5.64,-11.6,-7.2,3.25,3.85,mat='trim')  # COREY HOTEL sign band, lettering not modelled
    s.steps(((6.1,-4.4),(6.1,4.4)),0.5,w=2.0,top=0.4,n=2); s.steps(((5.5,-13.8),(5.5,-5.0)),0.5,w=2.0,top=0.4,n=2)
    # Stage 5 fix (judge largest discrepancy)
    s.brackets(((7.55,-13.4),(7.55,4.2)),3.05,n=18); s.rail(((7.5,-13.4),(7.5,4.2)),0.55,1.35,n=24)
    for v in (-13.2,-10.5,-7.8,-5.2,-2.6,0.2,2.8,4.0): s.column(7.45,v,0,3.2,0.14,mat='trim')
    s.box(7.35,7.62,-13.5,4.3,2.72,3.08,mat='trim')  # gingerbread spandrel band
    s.win(((6.6,-1.2),(6.6,1.2)),0.5,1.0,5.35,6.25); s.win(((6.0,-10.6),(6.0,-8.2)),0.5,1.0,5.15,6.05)
    s.box(5.5,5.78,-12.1,-6.7,3.18,3.98,mat='trim')
    for i in range(10): s.box(5.78,5.86,-11.7+i*0.5,-11.42+i*0.5,3.38,3.78,mat='accent')  # COREY HOTEL lettering ticks
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.8m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
