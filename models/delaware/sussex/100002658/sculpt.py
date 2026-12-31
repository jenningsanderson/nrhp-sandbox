#!/usr/bin/env python3
"""Godwin School (Sussex County, Delaware).
Evidence: NPS Text Sec.7 + embedded photos pp.30-39 viewed (separate Photos PDF not digitized). 1897 frame gable-front one-teacher school, 3 bays deep, reconstructed west vestibule (slightly wider/taller than original), white clapboards, dark-green corner boards/shutters/trim, brick foundation with louvered vents, asphalt gable roof, ornamental rafter tails, 3 symmetrically placed shuttered windows each side, blank rear (east) wall, vestibule side window south, west entrance with brick steps. Reconstructed privy SE is non-contributing, NOT modelled.
MATCH: chosen 66c7212d score 140, point-in-footprint, name 'Godwin School', 83.2m2; main 9.8x6.8m + vestibule 3.4x5.1m in footprint. Anchor unverified.
Frame u at -16.3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import sys
from pathlib import Path
REF="100002658"; NAME="Godwin School"; GERS="66c7212d-ef9b-4b08-b34b-885b55e87271"
ANG=-16.3; EAVE=3.6; TOTAL=5.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.48, 0.34, 0.2, 1]; ACCENT=[0.08, 0.28, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-75.346559, 38.6006693)
FOOTPRINTS=[
 {'gersId': '66c7212d-ef9b-4b08-b34b-885b55e87271', 'version': 1, 'outline': [[-75.3466054, 38.6007042], [-75.3466221, 38.6006599], [-75.3465845, 38.6006513], [-75.3465873, 38.6006437], [-75.3464796, 38.600619], [-75.3464575, 38.6006777], [-75.3465665, 38.6007028], [-75.3465691, 38.6006958], [-75.3466054, 38.6007042]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007d676ac82ed652c0f1c80ee0e34c434089e4750e2fd652c06242716ce24c43403c33c1702ed652c063e64c24e24c43405fad7f7c2ed652c033068ce4e14c4340cbaec5b82cd652c0992d5915e14c43400dfd135c2cd652c0df77c201e34c4340e8d841252ed652c0cd4e50d4e34c4340779329302ed652c01aec9799e34c43407d676ac82ed652c0f1c80ee0e34c4340",-75.346559,38.6006693)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(-1.75,8.35,-3.55,3.52,0,0.4,mat='accent'); s.box(-5.12,-1.6,-2.69,2.72,0,0.4,mat='accent')
    s.walls(-1.6,8.2,-3.4,3.37,0.4,3.6)
    s.roof_gable(-1.6,8.2,-3.4,3.37,3.6,5.6,axis='u',over=0.35)
    s.walls(-4.97,-1.6,-2.54,2.57,0.4,3.0)
    s.roof_gable(-4.97,-1.6,-2.54,2.57,3.0,4.65,axis='u',over=0.3)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k='rect':[s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-4.97,2.57),(-4.97,-2.54),[0.5],1.0,0.4,2.5,'door')
    W((-4.97,-2.54),(-1.6,-2.54),[0.55],0.8,1.2,2.3)
    W((-1.6,-3.4),(8.2,-3.4),[0.25,0.5,0.75],0.85,1.25,2.75)
    W((8.2,3.37),(-1.6,3.37),[0.25,0.5,0.75],0.85,1.25,2.75)
    for u in (0.85,3.3,5.75):
        for v,sgn in ((-3.4,-1),(3.37,1)):
            s.box(u-0.85,u-0.48,min(v,v+sgn*0.08),max(v,v+sgn*0.08),1.25,2.75,mat='accent')
            s.box(u+0.48,u+0.85,min(v,v+sgn*0.08),max(v,v+sgn*0.08),1.25,2.75,mat='accent')
    s.steps(((-4.97,2.57),(-4.97,-2.54)),0.5,w=1.6,top=0.4,n=3)
def finish(s):
    for u,v in ((-1.6,-3.4),(-1.6,3.37),(8.2,-3.4),(8.2,3.37),(-4.97,-2.54),(-4.97,2.57)):
        s.box(u-0.09,u+0.09,v-0.09,v+0.09,0.4,3.55,mat='accent')
    s.band(-1.6,8.2,-3.4,3.37,3.35,3.6,mat='accent',off=0.07)
    s.brackets(((-1.6,-3.4),(8.2,-3.4)),3.6,n=12); s.brackets(((8.2,3.37),(-1.6,3.37)),3.6,n=12)
    for u in (-0.5,2.0,4.5,7.0): s.box(u-0.3,u+0.3,-3.58,-3.48,0.08,0.32,mat='trim')

def build():
    s=_sculptor(); massing(s); openings(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 5.6m from photo proportion (single classroom, steep gable); no Overture height.',photo_credit='NRHP nomination Text PDF (photos embedded; separate Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
