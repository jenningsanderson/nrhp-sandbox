#!/usr/bin/env python3
"""Allen, Richard, School (Sussex County, Delaware).
Evidence: NPS Text Sec.7 + embedded photos pp.37-44 viewed (separate Photos PDF not digitized). H-plan: 1923 east + 1954 west single-story running-bond brick gable wings (ridge N-S, Colonial Revival raking cornice/gable returns, quarter/half-round garret windows, exterior square chimney on east wing north+south gables), white-painted brick 3-bay central connector with flat entablature, double-leaf door, 'RICHARD ALLEN SCHOOL' sign band (lettering not modelled), 1/1 window + equipment door, brick ramp wall in front of west wing; each wing outer elevation 2 bays x 6 grouped tall windows; 1964 flat-roof brick rear addition, south ribbon of 12 windows, concrete coping. 2002 temporary classroom west is non-contributing, NOT modelled (outside footprint).
MATCH: chosen 13665b3b score 90, point-in-footprint, 732.5m2, H+rear-addition outline. Anchor unverified.
Frame u at 13.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import sys
from pathlib import Path
REF="100004083"; NAME="Allen, Richard, School"; GERS="13665b3b-a5ac-4eed-9fc4-cbd67df2f282"
ANG=13.1; EAVE=4.0; TOTAL=6.3
WALL=[0.58, 0.26, 0.18, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.37583078333334, 38.68997165)
FOOTPRINTS=[
 {'gersId': '13665b3b-a5ac-4eed-9fc4-cbd67df2f282', 'version': 2, 'outline': [[-75.3758903, 38.6900733], [-75.3759703, 38.6900586], [-75.3759096, 38.6898568], [-75.375979, 38.6898441], [-75.375957, 38.6897708], [-75.3756954, 38.6898187], [-75.3757237, 38.6899127], [-75.3756531, 38.6899257], [-75.3757076, 38.690107], [-75.3757912, 38.6900917], [-75.3757965, 38.6901093], [-75.3758957, 38.6900911], [-75.3758903, 38.6900733]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008d5830960ed852c0e1ab6752545843401cb1bbe50fd852c06aa917d753584340289023e70ed852c02c76453a4d584340e63e390a10d852c0566bbccf4c584340f2ecf2ad0fd852c02dded9684a5843407d10b8640bd852c0a955aafa4b58434041f56adb0bd852c02bcc310f4f58434006c94cb30ad852c0c0153f7c4f584340f4b6e3970bd852c0cede196d55584340f98788f60cd852c0db5ec1ec54584340e25cc30c0dd852c02e15658055584340408dd6ac0ed852c05de1b8e7545843408d5830960ed852c0e1ab675254584340",-75.37583078333334,38.68997165)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(6.35,13.85,-8.45,12.14,0,4.0)
    s.roof_gable(6.35,13.85,-8.45,12.14,4.0,6.3,axis='v',over=0.35)
    s.walls(-9.6,-2.5,-10.8,12.1,0,4.0)
    s.roof_gable(-9.6,-2.5,-10.8,12.1,4.0,6.3,axis='v',over=0.35)
    s.walls(-2.5,6.35,6.0,14.14,0,3.7,mat='trim')
    s.box(-2.7,6.55,5.8,14.35,3.7,3.88,mat='trim')  # flat entablature
    s.roof_hip(-2.5,6.35,6.0,14.14,3.82,4.3,2.0,over=0.15)  # shallow hipped connector roof (Sec.7)
    s.walls(-0.5,4.5,-6.0,6.0,0,3.2,mat='trim')  # covered central corridor
    s.roof_hip(-0.5,4.5,-6.0,6.0,3.2,3.68,1.7,over=0.15)
    s.walls(-15.75,7.64,-19.14,-8.45,0,3.4)
    s.box(-15.9,7.8,-19.3,-8.3,3.4,3.62,mat='roof')
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k='rect',m='accent':[s.win((p,q),t,w,h0,h1,k,mat=m) for t in ts]
    # Stage 5: two 6-window groups per outer elevation separated by a narrow
    # (0.8 m) brick panel, each group under its prominent white vinyl panel
    # band above the windows (photos pp.37-44; Sec.7 east/west elevations).
    for base in (-2.0,4.6):
        W((13.85,base),(13.85,base+5.8),[(i+0.5)/6 for i in range(6)],0.78,1.05,2.45)
        W((-9.6,base+5.8),(-9.6,base),[(i+0.5)/6 for i in range(6)],0.78,1.05,2.45)
        s.box(13.85,13.98,base-0.15,base+5.95,2.45,3.85,mat='trim')
        s.box(-9.73,-9.6,base-0.15,base+5.95,2.45,3.85,mat='trim')
        s.box(13.85,13.96,base-0.15,base+5.95,0.9,1.05,mat='trim')  # single cast sill
        s.box(-9.71,-9.6,base-0.15,base+5.95,0.9,1.05,mat='trim')
    W((-2.5,14.14),(6.35,14.14),[0.5],1.8,0.15,2.7,'door')
    W((-2.5,14.14),(6.35,14.14),[0.85],1.0,1.0,2.6)
    W((-2.5,14.14),(6.35,14.14),[0.14],0.95,0.15,2.6,'door')
    # Boarded garret windows: quarter-round flanking east chimneys, half-round west
    W((6.35,12.14),(13.85,12.14),[0.28,0.72],0.95,4.6,5.25,'arch','trim')
    W((-9.6,12.1),(-2.5,12.1),[0.5],1.3,4.55,5.2,'arch','trim')
    W((13.85,-8.45),(6.35,-8.45),[0.28,0.72],0.95,4.6,5.25,'arch','trim')
    # 1964 south ribbon: cast concrete panels behind/between the 12 windows
    s.seg((-15.75,-19.14),(7.64,-19.14),1.2,2.9,mat='trim',off=0.03)
    W((-15.75,-19.14),(7.64,-19.14),[(i+0.5)/12 for i in range(12)],0.95,1.35,2.75)
    s.steps(((-2.5,14.14),(6.35,14.14)),0.5,w=2.4,top=0.35,n=2)
def finish(s):
    s.box(-2.5,6.35,14.14,14.3,3.05,3.62,mat='accent')  # RICHARD ALLEN SCHOOL sign band
    for i in range(18):  # letter blocks on the sign band (lettering itself not modelled)
        u=-1.9+i*0.42; s.box(u,u+0.24,14.3,14.36,3.2,3.47,mat='trim')
    # Brick ramp wall, stepped down toward the connector door
    for i,(a,b) in enumerate(((-9.4,-7.3),(-7.3,-5.2),(-5.2,-3.1),(-3.1,-1.0))):
        s.box(a,b,13.9,14.55,0,1.12-i*0.18,mat='wall')
    s.chimney(10.1,12.35,0,7.15,0.95,mat='wall')
    s.chimney(10.1,-8.65,0,7.15,0.95,mat='wall')
    s.band(6.35,13.85,-8.45,12.14,3.72,4.0,mat='trim',off=0.08)
    s.band(-9.6,-2.5,-10.8,12.1,3.72,4.0,mat='trim',off=0.08)
    # White-painted soldier course / foundation
    s.band(6.35,13.85,-8.45,12.14,0,0.35,mat='trim',off=0.05)
    s.band(-9.6,-2.5,-10.8,12.1,0,0.35,mat='trim',off=0.05)
    # Gable returns at the four wing corners
    for u,v in ((6.35,12.14),(13.85,12.14),(6.35,-8.45),(13.85,-8.45),
                (-9.6,12.1),(-2.5,12.1),(-9.6,-10.8),(-2.5,-10.8)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,3.72,4.02,mat='trim')
    s.box(-15.75,7.64,-19.3,-19.14,3.4,3.66,mat='trim')

def build():
    s=_sculptor(); massing(s); openings(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0/ridge 6.3m from photo proportion + single-story wings; Overture height 4.40m is near eave, not ridge.',photo_credit='NRHP nomination Text PDF (photos embedded; separate Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
