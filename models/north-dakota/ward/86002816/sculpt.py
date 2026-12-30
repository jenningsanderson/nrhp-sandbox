#!/usr/bin/env python3
"""Westland Oil Filling Station (86002816), 510 E. Central Ave., Minot.
Evidence read/viewed 2026-12-30: Westland Oil Filling Station 1929 domestic English-cottage gas station, steeply pitched flared side-gable wood-shingle roof, decorative timbers in stucco, fieldstone base and rounded-arch entry surround, flared facade walls, tree-motif timbers east gable squirrel west gable, false window shutters timber spandrels, main entry chimney-like projection rounded-arch wood door, rear auto service area flat roof stepped parapet garage entries north/south industrial sash. Section 7 read; Photos PDF fetched.
Match: reassigned: named Atypical Brewery footprint 164m2 is former Westland station at 510 E Central; larger top outline rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='86002816'; NAME='Westland Oil Filling Station'; GERS='29a936f6-775e-4f48-a8df-78946dc4fa2d'
ANG=-161.0; EAVE=4.2; TOTAL=7.2
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.46, 0.38, 0.3, 1]; ACCENT=[0.52, 0.46, 0.4, 1]; TEXTURE='stucco'
ANCHOR=(-101.285459575,48.236169125)
FOOTPRINTS=[
 {"gersId": '29a936f6-775e-4f48-a8df-78946dc4fa2d', "version": 1, "outline": [[-101.2853771, 48.2362232], [-101.2855434, 48.2362339], [-101.2855434, 48.2361088], [-101.2853744, 48.2361106], [-101.2853771, 48.2362232]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c0e14f9e435259c03a47d38f3c1e4840ac25d357465259c0705a95e93c1e4840ac25d357465259c01e262bd0381e484066c7fc92435259c0969e44df381e4840c0e14f9e435259c03a47d38f3c1e4840',-101.285459575,48.236169125)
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
    s.walls(X(0.06),X(0.94),Y(0.06),Y(0.62),0,4.2)
    s.roof_gable(X(0.06),X(0.94),Y(0.06),Y(0.62),4.2,7.2,axis="u")
    s.walls(X(0.1),X(0.9),Y(0.62),Y(0.97),0,3.6)
    s.box(X(0.1),X(0.9),Y(0.62),Y(0.97),3.6,4.2,mat="roof")

def identity(s):
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.62))),0.250,1.0,1.2,3.0,"rect")
    s.win(((X(0.06),Y(0.62)),(X(0.06),Y(0.06))),0.250,1.0,1.2,3.0,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.62))),0.750,1.0,1.2,3.0,"rect")
    s.win(((X(0.06),Y(0.62)),(X(0.06),Y(0.06))),0.750,1.0,1.2,3.0,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,1.3,0.15,2.8,"door")

def finish(s):
    s.chimney(X(0.5),Y(0.3),5.3999999999999995,7.6,0.85)
    s.box(X(0.33999999999999997),X(0.66),Y(0.06)-0.14,Y(0.06)+0.02,3.25,3.95,mat="trim")

def stage5(s):
# decorative timbers/tree motifs, fieldstone base, arched entry, shutters, garage entries
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.62),0,1.05,mat="accent",off=0.08)
    for f in (0.10,0.30,0.70,0.90):
        s.box(X(f)-0.11,X(f)+0.11,Y(0.06)-0.16,Y(0.06)-0.02,1.0,4.15,mat="accent")
    s.box(X(0.08),X(0.92),Y(0.06)-0.16,Y(0.06)-0.02,3.85,4.12,mat="accent")
    for fx in (0.06,0.94):
        s.box(X(fx)-0.14,X(fx)+0.14,Y(0.34)-0.11,Y(0.34)+0.11,4.2,6.9,mat="accent")
        s.box(X(fx)-0.14,X(fx)+0.14,Y(0.20)-0.11,Y(0.20)+0.11,4.2,5.9,mat="accent")
        s.box(X(fx)-0.14,X(fx)+0.14,Y(0.48)-0.11,Y(0.48)+0.11,4.2,5.9,mat="accent")
    s.box(X(0.42),X(0.58),Y(0.06)-0.55,Y(0.06)+0.02,0,3.9,mat="accent")
    s.win(((X(0.42),Y(0.06)-0.55),(X(0.58),Y(0.06)-0.55)),0.5,1.45,0.1,3.55,"arch")
    for t in (0.18,0.82):
        for dt in (-0.055,0.055):
            s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),t+dt,0.62,1.25,2.95,"rect",mat="accent")
    for t in (0.28,0.72):
        s.win(((X(0.1),Y(0.97)),(X(0.9),Y(0.97))),t,2.6,0.1,3.1,"door")
    s.band(X(0.1),X(0.9),Y(0.62),Y(0.97),3.6,4.25,mat="trim",off=0.06)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m, total 7.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
