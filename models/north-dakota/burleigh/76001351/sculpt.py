#!/usr/bin/env python3
"""Bismarck Civic Auditorium (76001351), 201 N. 6th St., Bismarck.
Evidence read/viewed 2026-12-30: Auditorium 70x124ft, facade west 44ft/sides 43ft/rear fly loft 56ft, cream pressed brick facade+south, yellow brick east+north, 5-part west facade recessed entrances, shell motifs in semicircular arches over middle upper windows, sandstone pilasters, Ionic frieze AUDITORIUM lettering, modillion cornice, stepped parapet + copper shield ornament. Drawing/photo viewed.
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='76001351'; NAME='Bismarck Civic Auditorium'; GERS='e52c58f7-88db-49b0-80c4-ef22df12cc5b'
ANG=0; EAVE=13.4; TOTAL=17.2
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.66, 0.56, 0.44, 1]; TEXTURE='brick'
ANCHOR=(-100.7826509, 46.8066839)
FOOTPRINTS=[
 {"gersId": 'e52c58f7-88db-49b0-80c4-ef22df12cc5b', "version": 1, "outline": [[-100.7828681, 46.8067415], [-100.7829566, 46.8067425], [-100.7829608, 46.8065593], [-100.7824623, 46.806554], [-100.782462, 46.8065675], [-100.7823688, 46.8065665], [-100.782364, 46.8067744], [-100.7823962, 46.8067748], [-100.7828027, 46.8067791], [-100.7828672, 46.8067798], [-100.7828681, 46.8067415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000003aa5cd821a3259c0ba69334e43674740fecbfff51b3259c08ae596564367474033839d071c3259c070e4cb553d6747409736c1dc133259c09f3a56293d67474037177fdb133259c01c42959a3d6747404a5a9654123259c04cc631923d67474056647440123259c001a02f6244674740f0e082c7123259c0549e8a65446747401dee7e70193259c054cc9c89446747401c47077f1a3259c066097c8f446747403aa5cd821a3259c0ba69334e43674740',-100.7826509,46.8066839)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.84),Y(0.08),Y(0.92),0,13.4)
    s.box(X(0.06),X(0.84),Y(0.08),Y(0.92),13.4,14.2,mat='roof')
    s.walls(X(0.84),X(0.98),Y(0.24),Y(0.76),0,17.0)
    s.box(X(0.84),X(0.98),Y(0.24),Y(0.76),17.0,17.6,mat='roof')
    s.box(X(0.02),X(0.07),Y(0.38),Y(0.62),13.4,15.4,mat='wall')
    s.pyramid(X(0.045),Y(0.50),1.2,3.4,15.4,16.6,mat='accent')

def identity(s):
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.100,1.7,0.4,4.2,"door")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.300,1.7,0.4,4.2,"door")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.500,1.7,0.4,4.2,"door")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.700,1.7,0.4,4.2,"door")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.900,1.7,0.4,4.2,"door")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.100,1.7,6.4,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.300,1.7,6.4,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.500,1.7,6.4,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.700,1.7,6.4,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.900,1.7,6.4,10.6,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.083,1.4,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.250,1.4,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.417,1.4,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.583,1.4,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.750,1.4,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.917,1.4,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.083,1.4,7.0,10.6,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.250,1.4,7.0,10.6,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.417,1.4,7.0,10.6,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.583,1.4,7.0,10.6,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.750,1.4,7.0,10.6,"arch")
    s.win(((X(0.84),Y(0.08)),(X(0.06),Y(0.08))),0.917,1.4,7.0,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.083,1.4,2.0,5.2,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.250,1.4,2.0,5.2,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.417,1.4,2.0,5.2,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.583,1.4,2.0,5.2,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.750,1.4,2.0,5.2,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.917,1.4,2.0,5.2,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.083,1.4,7.0,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.250,1.4,7.0,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.417,1.4,7.0,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.583,1.4,7.0,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.750,1.4,7.0,10.6,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.84),Y(0.92))),0.917,1.4,7.0,10.6,"arch")

def finish(s):
    s.band(X(0.06),X(0.84),Y(0.08),Y(0.92),11.4,12.4,mat='trim',off=0.12)
    s.band(X(0.06),X(0.84),Y(0.08),Y(0.92),0,0.9,mat='accent',off=0.08)
    s.steps(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.5,w=5.0,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.10,0.26,0.42,0.58,0.74,0.90): s.box(X(0.045),X(0.068),Y(f)-0.30,Y(f)+0.30,0.9,12.4,mat='accent')  # 5-part west pilasters
    for f in (0.18,0.34,0.50,0.66,0.82): s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),f,1.7,8.6,11.2,'arch')  # shell-arch upper windows
    s.box(X(0.02),X(0.075),Y(0.14),Y(0.86),12.4,13.15,mat='trim')  # Ionic frieze/lettering board
    for a,b,h in ((0.08,0.30,14.6),(0.30,0.70,15.3),(0.70,0.92,14.6)): s.box(X(0.03),X(0.08),Y(a),Y(b),13.4,h,mat='wall')  # stepped parapet
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.4m, total 17.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
