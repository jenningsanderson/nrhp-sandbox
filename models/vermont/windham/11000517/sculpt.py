#!/usr/bin/env python3
"""Broad Brook House (11000517), Guilford, Windham County, VT.
Evidence: 1817 Broad Brook House tavern/store: 2.5-story Federal 5x4-bay clapboard main block, gable roof corrugated metal, 1.5-story rear ell, two interior ridge chimneys, louvered shutters, centered doorway entablature. Photos PDF not digitized.
Match: Chosen c9216eed score 115.0, dist 0.0m, area 311m2, named 'Broad Brook House'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Broad Brook House'"]. Rejected neighbours: d0ace241 (25, 15m), eb8b3263 (11, 29m).
Footprint problem: none; named point-in footprint; ell merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 22 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="11000517"; NAME='Broad Brook House'; GERS="c9216eed-c3bd-47d8-9a64-56757b7bb85b"
ANG=22; EAVE=6.8; TOTAL=10.75; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.5751412111111, 42.81797663333334)
FOOTPRINTS=[{'gersId': 'c9216eed-c3bd-47d8-9a64-56757b7bb85b', 'version': 1, 'outline': [[-72.5752486, 42.8179943], [-72.5752881, 42.8179827], [-72.575216, 42.8178506], [-72.5750633, 42.8178955], [-72.5750942, 42.817952], [-72.5749963, 42.8179808], [-72.5750467, 42.818073], [-72.5751634, 42.8180387], [-72.5751543, 42.8180221], [-72.5752486, 42.8179943]]}]
U0,U1,V0,V1=(-10.88, 11.15, -10.7, 7.04)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a000000770481dfd02452c03f688709b4684540cad12d85d12452c0ce9838a8b3684540b308c556d02452c0ca011654af6845404fa84cd6cd2452c0d505bcccb0684540a247e757ce2452c051d9b0a6b26845408bf447bdcc2452c0c2604898b36845400e8bac90cd2452c0cc5eb69db6684540cb36267acf2452c062aefb7db5684540d729fb53cf2452c0df73bbf2b4684540770481dfd02452c03f688709b4684540",-72.5751412111111,42.81797663333334)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    def blk(a,b,c,d,e,r,roof='gu',mat='wall'):
        s.walls(a,b,c,d,0,e,mat=mat)
        if roof=='gu': s.roof_gable(a,b,c,d,e,r,axis='u',gable=mat)
        elif roof=='gv': s.roof_gable(a,b,c,d,e,r,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,e,r,inset=min(b-a,d-c)*0.32)
        elif roof=='flat': s.box(a,b,c,d,e-0.18,e,mat='roof')
        elif roof=='shedv': s.roof_shed_v(a,b,c,d,e,r)
        s.band(a,b,c,d,0,0.55,mat='accent',off=0.06)
        s.band(a,b,c,d,e-0.32,e,mat='trim',off=0.09)
    def W(seg,n,h0,h1,w=0.95,kind='rect',mat='accent',skip=()):
        for i in range(n):
            if i not in skip: s.win(seg,(i+0.5)/n,w,h0,h1,kind,mat=mat)
    def fN(a,b,v): return ((a,v),(b,v))
    def fS(a,b,v): return ((b,v),(a,v))
    def fE(u,c,d): return ((u,c),(u,d))
    def fW(u,c,d): return ((u,d),(u,c))

    blk(-10.8,1.0,-10.6,5.0,4.2,6.6,roof='gv')       # rear ell, west leg
    blk(1.0,2.5,-10.6,-4.0,4.2,5.8)                  # ell connector
    blk(1.0,11.0,-3.9,6.9,6.8,10.2)                  # Federal main block
    for h0,h1 in ((1.0,2.9),(4.1,6.0)):
        W(fN(1.0,11.0,6.9),5,h0,h1,1.0,skip=(2,) if h0<2 else ())
        W(fE(11.0,-3.9,6.9),4,h0,h1,1.0); W(fS(1.0,11.0,-3.9),5,h0,h1,1.0)
    s.win(fN(1.0,11.0,6.9),0.5,1.4,0.15,2.9,'door')
    s.box(4.7,7.3,6.9,7.75,3.15,3.5,mat='trim')      # doorway entablature
    for u in (4.95,7.05): s.column(u,7.55,0,3.15,r=0.12)
    for i in range(5):                                # louvered shutters, front
        u = 1.0+(i+0.5)/5*10.0
        for du in (-0.82,0.82):
            s.box(u+du-0.23,u+du+0.23,6.9,7.04,1.0,2.9,mat='trim')
            s.box(u+du-0.23,u+du+0.23,6.9,7.04,4.1,6.0,mat='trim')
    W(fW(-10.8,-10.6,5.0),5,1.0,2.8,0.9); W(fS(-10.8,2.5,-10.6),5,1.0,2.8,0.9); W(fN(-10.8,1.0,5.0),4,1.0,2.8,0.9)
    s.chimney(3.8,1.5,8.8,10.75,w=0.85,mat='accent'); s.chimney(8.4,1.5,8.8,10.75,w=0.85,mat='accent')
    s.chimney(-4.9,-2.8,5.4,7.15,w=0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.2m from documented stories/roof form in Section 7; Overture height 10.1 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
