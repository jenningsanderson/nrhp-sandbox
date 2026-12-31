#!/usr/bin/env python3
"""Grand Forks Near Southside Historic District (Boundary Increase) (06000533), 1216 Belmont Rd., Grand Forks.
Evidence read/viewed 2026-12-30: 1913 Prairie School foursquare, wood walls, asphalt roof, concrete foundation; photos viewed (2-story boxy house, hipped roof, front porch, dormer).
Match: reassigned: candidate 1, 81.7m2 at 4.5m, size/form fits foursquare; candidate 0 46.8m2 at 2.4m rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-1.54 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='06000533'; NAME='Grand Forks Near Southside Historic District (Boundary Increase)'; GERS='32ce379e-7cd3-45aa-a149-5670ef0ad804'
ANG=-1.54; EAVE=6.0; TOTAL=8.6
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.28, 0.38, 0.44, 1]; TEXTURE='wood'
ANCHOR=(-97.0296794000,47.9111701250)
FOOTPRINTS=[{"gersId": '32ce379e-7cd3-45aa-a149-5670ef0ad804', "version": 4, "outline": [[-97.0297492, 47.9111354], [-97.0296125, 47.911133], [-97.0296096, 47.9112048], [-97.0297463, 47.9112073], [-97.0297492, 47.9111354]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000042453069e74158c02b9db415a0f4474061c3d32be54158c037a79201a0f4474073e9a91fe54158c0a7fadf5ba2f44740546b065de74158c030b0d870a2f4474042453069e74158c02b9db415a0f44740',-97.0296794000,47.9111701250)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.roof_hip(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,TOTAL,min(WD,DP)*0.26)
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,3.30,4.79,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,3.30,4.79,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,3.30,4.79,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,3.30,4.79,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,3.30,4.79,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,3.30,4.79,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,3.30,4.79,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,3.30,4.79,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,3.30,4.79,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,3.30,4.79,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.00,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.25),X(0.75),Y(0.04-0.12),Y(0.04),2.9,3.15,mat='roof')
    [s.column(X(x),Y(0.04-0.09),0,2.9,r=0.12) for x in (0.28,0.42,0.58,0.72)]
    s.dormer(X(0.35),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.dormer(X(0.65),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.chimney(X(0.8),Y(0.62),EAVE,TOTAL-0.3,0.7)
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): enclosed glazed S sunroom/porch with mullions, hipped cap and central door (accent now glass), and larger regular upper sash.

    # enclosed glazed front sunroom/porch (S) replacing open stoop read
    s.box(X(0.20),X(0.80),Y(0.04)-1.55,Y(0.04),0.15,2.75,mat='accent')
    for f in (0.20,0.35,0.50,0.65,0.80): s.box(X(f)-0.09,X(f)+0.09,Y(0.04)-1.62,Y(0.04)-1.45,0.1,2.8,mat='trim')
    s.box(X(0.17),X(0.83),Y(0.04)-1.75,Y(0.04)+0.1,2.75,3.05,mat='roof')
    s.win(((X(0.20),Y(0.04)-1.58),(X(0.80),Y(0.04)-1.58)),0.5,1.5,0.12,2.65,'door')
    for t in (0.167,0.5,0.833): s.win(((X(0.04),Y(0.04)-0.18),(X(0.96),Y(0.04)-0.18)),t,1.25,3.45,5.35,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m, total 8.6m from Section 7/photo proportions; Overture height 2.785400867462158.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
