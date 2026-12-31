#!/usr/bin/env python3
"""Brooks House (80000343), Brattleboro, Windham County, VT.
Evidence: 1871 Brooks House Second Empire hotel: 4-5 story dark-red brick, 175ft Main/120ft High frontage 70ft deep spread-L, 25-bay Main facade, decked Mansard 5th story diamond gray slate with red/green courses, corner tower, 20+ dormers, marble/sandstone trim, cast-iron columns.
Match: Chosen caa72be3 score 25.0, dist 53.2m, area 1912m2, named 'Brooks House'; evidence ["name-sim 1.00 'Brooks House'"]. Rejected neighbours: 180660c9 (90, 0m), 75c02b5a (34, 6m), 7e18a8b9 (27, 13m).
Footprint problem: reassigned named footprint 'Brooks House'; point-in candidate is Paramount Building, rejected
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 108 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="80000343"; NAME='Brooks House'; GERS="caa72be3-e208-4377-b7af-f680b2a4cc69"
ANG=108; EAVE=13.6; TOTAL=20.5; FRONT="S"
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.82, 0.82, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-72.55882252222221, 42.852874316666664)
FOOTPRINTS=[{'gersId': 'caa72be3-e208-4377-b7af-f680b2a4cc69', 'version': 2, 'outline': [[-72.5586409, 42.8531312], [-72.5590542, 42.853142], [-72.5590636, 42.8530166], [-72.5590075, 42.853013], [-72.558988, 42.8530117], [-72.5588358, 42.8530057], [-72.5588269, 42.8529844], [-72.5587881, 42.8528988], [-72.5590076, 42.8528512], [-72.5589841, 42.852798], [-72.5590218, 42.8527925], [-72.5589665, 42.8526695], [-72.5587044, 42.8527273], [-72.5586735, 42.8526629], [-72.5586512, 42.8526192], [-72.5585964, 42.8526312], [-72.5583999, 42.8526741], [-72.558595, 42.8531084], [-72.5586409, 42.8531312]]}]
U0,U1,V0,V1=(-31.71, 33.98, -25.96, 18.26)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001300000050edc2c5c02352c03f993567336d4540416c448bc72352c0096ccec1336d45409498b1b2c72352c0f9f8dfa52f6d454000ae64c7c62352c00b08ad872f6d4540d0b69a75c62352c07d4dc57c2f6d454060353bf7c32352c09a66704a2f6d454001e8e6d1c32352c0c4ffc2972e6d454037b9292fc32352c01966b2c92b6d4540ca0dd0c7c62352c05c2d663a2a6d4540fa1e3f65c62352c00f0c207c286d454011305f03c72352c015e3fc4d286d4540d0436d1bc62352c0f9653046246d4540678819d0c12352c004f40c2b266d454014e97e4ec12352c09a01d30e246d4540c177f6f0c02352c089f83da0226d4540746a1d0bc02352c04dc6e704236d4540bd25efd2bc2352c0b8d2c66c246d4540622d3e05c02352c0b1f8f2a7326d454050edc2c5c02352c03f993567336d4540",-72.55882252222221,42.852874316666664)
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

    blk(-31.6,18.9,-25.9,-4.5,13.6,17.8,roof='hip')  # Main block, Mansard hip
    blk(14.0,27.0,-4.5,13.5,13.6,17.8,roof='hip')    # east (High St) wing of L
    s.box(-24.0,12.0,-21.0,-9.0,17.55,17.85,mat='roof')   # decked Mansard top
    s.box(17.0,24.0,-1.0,10.5,17.55,17.85,mat='roof')
    for h in (4.35,8.35,12.35):                       # marble/sandstone trim bands
        s.band(-31.6,18.9,-25.9,-4.5,h,h+0.32,mat='trim',off=0.1)
        s.band(14.0,27.0,-4.5,13.5,h,h+0.32,mat='trim',off=0.1)
    W(fS(-31.6,18.9,-25.9),25,0.35,3.9,1.35,skip=(12,))   # storefronts, 25 bays
    s.win(fS(-31.6,18.9,-25.9),0.5,2.2,0.15,4.1,'door')
    for h0,h1 in ((5.4,8.1),(9.4,12.1)):
        W(fS(-31.6,18.9,-25.9),25,h0,h1,0.95,'arch')
        W(fN(-31.6,14.0,-4.5),18,h0,h1,0.95,'arch')
        W(fE(27.0,-4.5,13.5),9,h0,h1,0.95,'arch'); W(fN(14.0,27.0,13.5),7,h0,h1,0.95,'arch')
    W(fE(27.0,-4.5,13.5),9,0.35,3.9,1.25)
    for i in range(13):                               # cast-iron colonnade
        s.column(-31.2+i*4.05,-26.35,0,4.35,r=0.13,mat='trim')
    s.box(-31.8,19.1,-26.7,-25.9,4.35,4.65,mat='trim')
    for i in range(12): s.dormer(-29.5+i*4.15,-24.9,'S',13.75,w=1.25,h=1.6)
    for i in range(4): s.dormer(-24.0+i*9.0,-5.5,'N',13.75,w=1.25,h=1.6)
    for i in range(4): s.dormer(26.0,-1.5+i*4.2,'E',13.75,w=1.25,h=1.6)
    s.cyl(18.9,-25.9,3.4,0,16.0,mat='wall',seg=18)   # corner tower
    s.cyl(18.9,-25.9,3.6,15.5,16.0,mat='trim',seg=18)
    s.cone(18.9,-25.9,3.9,16.0,20.5,seg=18)
    for k in range(5):
        a = -2.4+k*0.62
        s.win(((18.9+3.37*math.cos(a-0.14),-25.9+3.37*math.sin(a-0.14)),
               (18.9+3.37*math.cos(a+0.14),-25.9+3.37*math.sin(a+0.14))),0.5,0.85,9.4,12.1,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.6m/total 17.8m from documented stories/roof form in Section 7; Overture height 21.6 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
