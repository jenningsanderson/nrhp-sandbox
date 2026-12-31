#!/usr/bin/env python3
"""Avery Depot (84001142), Chicago, Milwaukee, St. Paul, and Pacific RR track, Avery, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
1910 one-story frame depot, long rectangular, passenger/office one end, freight other, outset sections on non-track side, small shed-roofed frame addition at former freight dock, thin two-tone horizontal/vertical siding, gable roof on large figure-four brackets extending at eaves to shelter track side, 1/1 double-hung sash simple frames, panel doors with large upper lights, three interior brick chimneys. Photo view from southwest, track facade with repeated windows/doors.
MATCH: Chosen 22d7d3e0 (name 'Avery Depot (Milwaukee Road)', 37.8x12.2 m, axis -26deg along track) by exact-name identity and depot proportion, rejecting nearest small sheds cc2b9ae8/f92974e6/8bc18343 (40-56 m2) and 5d19111f 'Avery Depot Train Car' (24.8x2.6 m rail car, not the building). NRHP point sits south of the named footprint toward the track.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -26deg, model 37.8x10.5 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001142"; NAME='Avery Depot'; GERS="22d7d3e0-6c3b-4e27-a977-1a3d215eb8e0"
ANG=-26; EAVE=3.6; TOTAL=6.2; W=37.8; D=10.5
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="wood"
ANCHOR=(-115.80732683333333,47.250801249999995)
FOOTPRINTS=[
 {'gersId': '22d7d3e0-6c3b-4e27-a977-1a3d215eb8e0', 'version': 3, 'outline': [[-115.8075597, 47.250907], [-115.8076197, 47.2508225], [-115.8071691, 47.2506751], [-115.8071001, 47.2507721], [-115.8072517, 47.2508217], [-115.8072607, 47.2508091], [-115.8075597, 47.250907]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005344e10eaff35cc032ab77b81da04740bec6890ab0f35cc0ec4ca1f31aa04740dfb595a8a8f35cc0f535261f16a047404b862d87a7f35cc0e71fd84c19a04740fcc80803aaf35cc04650ebec1aa047402676c828aaf35cc0040539831aa047405344e10eaff35cc032ab77b81da04740",-115.80732683333333,47.250801249999995)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def WIN(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.9)
    s.walls(U0+3,U0+11,V1,V1+1.4,0,3.3); s.roof_shed_v(U0+3,U0+11,V1,V1+1.4,3.6,3.1,over=0.2)
    s.walls(U1-8,U1-2,V1,V1+1.6,0,2.9); s.roof_shed_v(U1-8,U1-2,V1,V1+1.6,3.3,2.8,over=0.2)
    WIN(S,[0.08,0.16,0.24,0.36,0.44,0.56,0.64,0.76,0.84,0.92],1.0,1.1,2.7)
    s.win(S,0.30,1.1,0.2,2.7,'door'); s.win(S,0.70,1.4,0.2,2.8,'door')
    WIN(N,[0.2,0.45,0.8],1.0,1.1,2.7); s.win(Wd,0.5,1.0,1.1,2.7)
    s.brackets(((U0,V0-0.85),(U1,V0-0.85)),3.55,n=14)
    s.band(U0,U1,V0,V1,0.0,1.0,mat='accent')
    for u in (U0+8,CX,U1-8): s.chimney(u,CY,4.6,6.9,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
