#!/usr/bin/env python3
"""Crossett Experimental Forest Building No. 8 (93001086), AR 133 S of Crossett, Crossett.
Evidence: c.1940 CCC plain frame 1.5-story rectangular small residence, novelty siding, composition gable roof, interior chimney at gable intersection. Documented east elevation one-bay central front porch gabled roof intersecting main, four 6/6 double-hung, louvered vent pediment; north two 6/6 first + one second, rear L door stoop; west varied 6/6 incl double centre, rear L gable; south two 6/6 + smaller second. Photo viewed: long front facade, central projecting gable porch, windows either side, dark siding, light roof. Footprint long axis is EW, so long facade is modelled south and orientation discrepancy flagged. Photos PDF placeholder; plate in Text viewed.
MATCH: score 32.4, dist 7.6m, area 49.4m2, margin 16.2 over 371m2 OSM complex north (rejected: main complex, too large for small residence); nearest <=25m, 9.8x5.3m fits small residence; assumptive identity_held=true, orientation flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="93001086"; NAME='Crossett Experimental Forest Building No. 8'; GERS="8f7bcc29-406c-497d-af03-63303b0273b1"
ANG=0; EAVE=3.1; TOTAL=5.4
WALL=[0.45, 0.38, 0.3, 1]; ROOF=[0.55, 0.54, 0.5, 1]; ACCENT=[0.18, 0.22, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-91.93863213,33.03334169)
FOOTPRINTS=[{'gersId': '8f7bcc29-406c-497d-af03-63303b0273b1', 'version': 4, 'outline': [[-91.9386404, 33.0333294], [-91.9385734, 33.03333], [-91.9385739, 33.033375], [-91.9386785, 33.033374], [-91.9386779, 33.0333268], [-91.9386404, 33.0333272], [-91.9386404, 33.0333294]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000142d2faf12fc56c0667f45234484404050792a9611fc56c0e3fc4d28448440404458439811fc56c083c0caa14584404055bdfc4e13fc56c0b344679945844040977e784c13fc56c0480a760d44844040142d2faf12fc56c09c08d11044844040142d2faf12fc56c0667f452344844040",-91.93863213,33.03334169)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-4.8,4.8,-2.6,2.6,0,EAVE)
    s.roof_gable(-4.8,4.8,-2.6,2.6,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-1.6,1.6,-4.1,-2.6,0,2.8)  # central front porch projection
    s.roof_gable(-1.6,1.6,-4.1,-2.6,2.8,4.35,axis='v',over=0.35)
    s.walls(2.8,4.8,2.6,4.4,0,2.7); s.roof_gable(2.8,4.8,2.6,4.4,2.7,3.9,axis='v',over=0.3)  # rear L
def openings(s):
    F=((4.8,-2.6),(-4.8,-2.6)); Bk=((-4.8,2.6),(4.8,2.6)); Lf=((-4.8,2.6),(-4.8,-2.6)); Rt=((4.8,-2.6),(4.8,2.6))
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.95,1.05,2.45)
    s.win(((1.6,-4.1),(-1.6,-4.1)),0.5,1.1,0.2,2.45,'door')
    s.win(((1.6,-4.1),(-1.6,-4.1)),0.5,0.65,3.25,3.95)  # pediment louver
    for t in (0.25,0.55): s.win(Bk,t,0.95,1.05,2.45)
    s.win(Bk,0.4,0.85,3.45,4.55)
    s.win(Lf,0.5,1.3,1.05,2.45); s.win(Rt,0.5,0.95,1.05,2.45)
    for u in (-1.45,1.45): s.column(u,-3.95,0,2.8,0.10)
def refine(s):
    s.chimney(0,-1.2,4.2,6.0,0.7)
    s.steps((( -1.1,-4.1),(1.1,-4.1)),0.5,w=1.8,top=0.35,n=3)
    s.band(-4.8,4.8,-2.6,2.6,0,0.3,mat='trim',off=0.04)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.4m from nomination form, story count and photo proportion; Overture height 4.176334857940674 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
