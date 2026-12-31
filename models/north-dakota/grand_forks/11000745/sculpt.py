#!/usr/bin/env python3
"""B'nai Israel Synagogue and Montefiore Cemetery (11000745), 601 Cottonwood St. & 1450 N. Columbia Rd., Grand Forks.
Evidence read/viewed 2026-12-30: B'nai Israel Synagogue (1938) Art Deco, cream stucco over light wood framing, flat/low-slope roofs, four volumetric elements (vestibule, sanctuary, classrooms, semicircular apse), symmetrical linear plan; Section 7 read, Photos placeholder. Montefiore Cemetery excluded.
Match: held: 145.2m2 at 5.9m chosen; 130.5m2 rival at 11.6m flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-1.18 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='11000745'; NAME="B'nai Israel Synagogue and Montefiore Cemetery"; GERS='cfd27ad2-a212-48e6-a136-9f5ee0bcc3dc'
ANG=-1.18; EAVE=6.0; TOTAL=7.0
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.28, 0.38, 0.44, 1]; TEXTURE='stucco'
ANCHOR=(-97.0313737000,47.9166633750)
FOOTPRINTS=[{"gersId": 'cfd27ad2-a212-48e6-a136-9f5ee0bcc3dc', "version": 4, "outline": [[-97.0314973, 47.9167001], [-97.0314995, 47.9166301], [-97.0312501, 47.9166266], [-97.0312479, 47.9166967], [-97.0314973, 47.9167001]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000635a400d044258c0b6deca6d56f54740c8957a16044258c0bd03972254f54740ca5f6b00004258c064d23a0554f54740652431f7ff4158c0f26c455156f54740635a400d044258c0b6deca6d56f54740',-97.0313737000,47.9166633750)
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
    s.prism([(X(0.04),Y(0.04)),(X(0.96),Y(0.04)),(X(0.96),Y(0.96)),(X(0.04),Y(0.96))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.00,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.cyl(X(0.5),Y(0.96),min(WD,DP)*0.22,0,EAVE*0.82,mat='wall',seg=14)
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): stepped Deco parapet, vertical fins, grouped tall S glazing with chevron bands and arched entry; apse windows on N (cemetery still excluded).

    # Art Deco S front: stepped parapet, fins, grouped tall glazing, arched entry
    s.box(X(0.38),X(0.62),Y(0.04)-0.35,Y(0.20),EAVE,EAVE+1.15,mat='wall')
    s.box(X(0.44),X(0.56),Y(0.04)-0.35,Y(0.20),EAVE+1.15,EAVE+1.85,mat='wall')
    for i in range(9): s.box(X(0.08+0.105*i)-0.13,X(0.08+0.105*i)+0.13,Y(0.04)-0.34,Y(0.04)-0.04,0.6,EAVE,mat='trim')
    for t in (0.16,0.27,0.38,0.62,0.73,0.84): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.05,1.15,5.15,'rect')
    s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),0.5,2.2,0.12,4.3,'arch')
    for h in (5.35,5.75): s.seg((X(0.06),Y(0.04)-0.26),(X(0.94),Y(0.04)-0.26),h,h+0.24,'trim')
    for t in (0.3,0.5,0.7): s.win(((X(0.30),Y(0.96)+0.9),(X(0.70),Y(0.96)+0.9)),t,0.95,1.3,4.6,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m, total 7.0m from Section 7/photo proportions; Overture height 5.822223663330078.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
