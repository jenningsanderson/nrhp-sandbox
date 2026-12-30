#!/usr/bin/env python3
"""Federal Building and U.S. Post Office (100006635), 657 2nd Ave. North, Fargo.
Evidence read/viewed 2026-12-30: 1969-70 New Formalism Federal Building/Post Office (GSA substitute): single-story post-office workspace with mezzanine, 4-story office tower above eastern part, single-story black-granite section, tall colonnades, white quartz aggregate; NPS text/photos not digitized.
Match: held: NPS not digitized (GSA fact-sheet substitute) + merged block footprint 5921m2; principal sections modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100006635'; NAME='Federal Building and U.S. Post Office'; GERS='89613313-2dcc-4afc-a6c4-8eb40f144bd9'
ANG=0; EAVE=5.5; TOTAL=17.0
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.16, 0.17, 1]; TEXTURE='stone'
ANCHOR=(-96.79012313157895,46.878392442105266)
FOOTPRINTS=[{"gersId": '89613313-2dcc-4afc-a6c4-8eb40f144bd9', "version": 2, "outline": [[-96.7895278, 46.8787104], [-96.7895188, 46.8787409], [-96.78955, 46.8787452], [-96.7896137, 46.878754], [-96.7906617, 46.8789096], [-96.7908211, 46.8783988], [-96.7908018, 46.8783951], [-96.790822, 46.8783197], [-96.7905351, 46.8782825], [-96.7905283, 46.8783056], [-96.7903321, 46.8782784], [-96.7903451, 46.8782348], [-96.7902147, 46.8782167], [-96.7900949, 46.8782001], [-96.7899739, 46.8781833], [-96.7898697, 46.878169], [-96.7897414, 46.8781506], [-96.7897165, 46.878234], [-96.7896709, 46.8782277], [-96.7895278, 46.8787104]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000140000001a129c9f873258c0da53179579704740f064dc79873258c02c94f1947a704740a323b9fc873258c02cc203b97a7047404f7ee607893258c0569dd5027b704740c9ec87339a3258c0fa111a1c80704740275f1ad09c3258c03e6c335f6f7047408c27277f9c3258c0bbbb29406f70474045bde0d39c3258c05d77a9c76c704740c4358820983258c016139b8f6b70474000c40204983258c063f261516c704740a89e16cd943258c04064366d6b70474072439d03953258c0c41a78ff697047406254ade0923258c089a6a26769704740210f33ea903258c0066c62dc68704740644cb0ee8e3258c05ab2744f687047407c66a4398d3258c036ae7fd7677047400653831f8b3258c03cfb253d67704740242713b78a3258c01d1ec2f8697047409686d0f7893258c07cf8e8c3697047401a129c9f873258c0da53179579704740',-96.79012313157895,46.878392442105266)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.12),Y(0.88),0,EAVE)
    s.box(X(0.05),X(0.95),Y(0.12),Y(0.88),EAVE,EAVE+0.45,mat='roof')
    s.walls(X(0.55),X(0.95),Y(0.15),Y(0.85),0,16.0); s.box(X(0.55),X(0.95),Y(0.15),Y(0.85),16.0,16.6,mat='roof')
def identity(s):
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.050,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.150,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.250,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.350,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.650,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.750,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.850,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.950,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.050,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.150,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.250,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.350,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.450,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.550,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.650,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.750,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.850,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.88)),(X(0.05),Y(0.88))),0.950,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.071,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.214,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.357,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.500,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.643,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.786,1.6,1.0,4.2,'rect')
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.929,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.071,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.214,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.357,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.500,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.643,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.786,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.929,1.6,1.0,4.2,'rect')
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.05),X(0.95),Y(0.12),Y(0.88),0,0.9,mat='trim',off=0.06)
    s.band(X(0.05),X(0.95),Y(0.12),Y(0.88),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.08),X(0.92),Y(0.06),Y(0.10),4.6,5.2,mat='accent'); [s.column(X(f),Y(0.08),0,4.6,0.28) for f in (0.15,0.30,0.45,0.60,0.75,0.90)]; [s.win(((X(0.55),Y(0.15)),(X(0.95),Y(0.15))),tt,1.0,hh,hh+2.2,'rect') for tt in (0.2,0.4,0.6,0.8) for hh in (7.0,10.0,13.0)]; [s.win(((X(0.95),Y(0.15)),(X(0.95),Y(0.85))),tt,1.0,hh,hh+2.2,'rect') for tt in (0.25,0.5,0.75) for hh in (7.0,10.0,13.0)]
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): tall S colonnade with entablature, mezzanine band, black-granite W cladding, and white-quartz tower fins with glazing panels.
    # tall colonnade + entablature (S), mezzanine band, black-granite W section
    for i in range(9): s.column(X(0.08+0.105*i),Y(0.085),0,5.5,0.34)
    s.box(X(0.04),X(0.96),Y(0.055),Y(0.115),5.5,6.05,mat='trim')
    s.seg((X(0.05),Y(0.115)),(X(0.95),Y(0.115)),2.7,3.15,'trim')
    s.box(X(0.05),X(0.34),Y(0.10),Y(0.13),0,5.5,mat='accent')
    # white-quartz tower fins + glazing panels (S tower face)
    for i in range(7): s.box(X(0.57+0.06*i)-0.22,X(0.57+0.06*i)+0.22,Y(0.125),Y(0.155),5.5,16.0,mat='trim')
    for i in range(6):
        for h in (6.2,9.4,12.6): s.box(X(0.585+0.06*i),X(0.625+0.06*i),Y(0.13),Y(0.15),h,h+2.4,mat='accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5m, total 17.0m from Section 7/photo proportions; Overture height 9.745503425598145.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
