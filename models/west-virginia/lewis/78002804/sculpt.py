#!/usr/bin/env python3
"""Bennett, Jonathan M., House (Court Ave., Weston).
Evidence: High Victorian Italianate brick mansion 1874-75, seventeen rooms, mansarded 4.5-story entrance tower between north-south main block and east-west ell, high-pitched gabled ell, gabled dormers, tall corbel-capped chimney, heavy brackets, balustraded tower balcony, elaborate bargeboard lattice with pendant at front gable, pressed-tin window hoods, segmental/round window heads, veranda. Photos: red brick, tall mansard tower with dormers/balcony, steep front gable with bargeboard, bay windows, columned porch.
MATCH: Point-in-footprint score 90, name Louis Bennett Public Library (reuse), 356.1 m2 L footprint; accepted.
Frame u at 144 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002804"; NAME='Bennett, Jonathan M., House'; GERS="83cc0fc0-b74e-49a2-a78e-b3208739d14d"
ANG=144; EAVE=8.0; TOTAL=17.4
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-80.46521454285714, 39.036468428571425)
FOOTPRINTS=[
 {'gersId': '83cc0fc0-b74e-49a2-a78e-b3208739d14d', 'version': 2, 'outline': [[-80.4650586, 39.0365079], [-80.4652518, 39.0366193], [-80.4653823, 39.0364827], [-80.4652381, 39.0363996], [-80.4652356, 39.0364023], [-80.4651922, 39.0364477], [-80.4651432, 39.0364195], [-80.4650586, 39.0365079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000004f6e2585c31d54c0d745764aac844340ee597cafc61d54c082f3f3f0af844340c9a8d7d2c81d54c055af1177ab8443409a160676c61d54c033cbf9bda8844340d6bb896bc61d54c0e5ff9fd4a8844340ad5681b5c51d54c0d8c17751aa8443403cfdfbe7c41d54c0e5b7e864a98443404f6e2585c31d54c0d745764aac844340",-80.46521454285714,39.036468428571425)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 6 (re-judge fix): 4.5-storey mansarded tower re-scaled to
    # dominate the roofscape per photos -- wider/taller projecting volume
    # in the L-notch, walls to 13.6 m and mansard apex 17.4 m, clear above
    # the main ridge (11.2 m) and ell ridge (10.2 m); balustraded balcony
    # raised to below the mansard, larger mansard dormers, bargeboard
    # lattice/pendant enlarged. Stage-5 bay windows/hoods/veranda retained.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.box(-2.9,12.6,-11.5,7.3,0,0.8,mat='trim')
    s.box(-8.3,-2.9,-11.5,0.7,0,0.8,mat='trim')
    s.walls(-2.9,12.6,-11.5,7.3,0.8,8.0)                    # main block
    s.roof_gable(-2.9,12.6,-11.5,7.3,8.0,11.2,axis='v',over=0.4)
    s.walls(-8.3,-2.9,-11.5,0.7,0.8,7.6)                    # ell
    s.roof_gable(-8.3,-2.9,-11.5,0.7,7.6,10.2,axis='u',over=0.4)
    # entrance tower in the notch, projecting, rising clear above both roofs
    s.box(-6.25,-1.35,0.8,5.85,0,0.8,mat='trim')
    s.walls(-6.0,-1.6,1.0,5.6,0.8,13.6)
    s.band(-6.0,-1.6,1.0,5.6,8.9,9.2,mat='trim',off=0.1)    # storey band
    s.band(-6.0,-1.6,1.0,5.6,13.25,13.6,mat='trim',off=0.12)  # mansard eave band
    s.roof_hip(-6.0,-1.6,1.0,5.6,13.6,15.7,inset=0.85,over=0.4)   # steep mansard
    s.roof_hip(-5.15,-2.45,1.85,4.75,15.7,17.4,inset=0.55,over=0.18)  # mansard cap
    s.dormer(-3.8,5.15,'N',14.0,w=1.35,h=1.7,depth=1.25)
    s.dormer(-5.55,3.3,'W',14.0,w=1.35,h=1.7,depth=1.25)
    s.dormer(-2.05,3.3,'E',14.0,w=1.35,h=1.7,depth=1.25)
    W(((-6.0,5.6),(-1.6,5.6)),[0.5],1.15,1.6,4.6,'arch')
    W(((-6.0,5.6),(-1.6,5.6)),[0.5],1.05,5.4,8.0,'arch')
    W(((-6.0,5.6),(-1.6,5.6)),[0.5],0.98,9.5,11.45,'arch')
    W(((-6.0,5.6),(-1.6,5.6)),[0.5],0.9,11.95,13.15,'arch')
    W(((-6.0,5.6),(-6.0,1.0)),[0.5],0.95,5.4,8.0,'arch')
    W(((-6.0,5.6),(-6.0,1.0)),[0.5],0.9,9.5,11.45,'arch')
    W(((-6.0,5.6),(-6.0,1.0)),[0.5],0.85,11.95,13.15,'arch')
    W(((-6.0,1.0),(-6.0,5.6)),[0.5],1.0,1.6,4.4,'arch')
    W(((-1.6,1.0),(-1.6,5.6)),[0.5],0.9,9.5,11.45,'arch')
    # balustraded tower balcony below the mansard, front + west return
    s.box(-6.4,-1.2,5.6,6.5,11.0,11.27,mat='trim')
    s.box(-6.4,-6.0,1.6,6.5,11.0,11.27,mat='trim')
    s.rail(((-6.32,6.42),(-1.28,6.42)),11.27,12.17,n=13)
    s.rail(((-6.32,6.42),(-6.32,1.75)),11.27,12.17,n=9)
    s.brackets(((-6.0,5.78),(-1.6,5.78)),11.0,n=7)
    s.brackets(((-6.18,5.4),(-6.18,1.4)),11.0,n=6)
    # enlarged veranda across tower front
    s.box(-7.6,-0.6,5.6,7.5,0.8,1.15,mat='trim')
    s.roof_shed_v(-7.6,-0.6,5.5,7.65,4.55,4.1,over=0.12)
    for u in (-7.2,-5.6,-4.0,-2.4,-1.0):
        s.column(u,7.25,1.15,4.15,r=0.14)
    W(((-6.0,5.6),(-1.6,5.6)),[0.5],1.4,0.8,4.2,'door')
    # bay window on main front + bay on ell west face
    s.box(3.6,7.2,7.3,8.15,0.8,7.4,mat='wall')
    s.roof_hip(3.6,7.2,7.3,8.15,7.4,8.3,inset=0.8,over=0.2)
    W(((3.6,8.15),(7.2,8.15)),[0.22,0.5,0.78],0.95,1.6,4.4,'arch')
    W(((3.6,8.15),(7.2,8.15)),[0.22,0.5,0.78],0.9,5.2,7.1,'arch')
    s.box(-9.15,-8.3,-7.6,-4.4,0.8,7.0,mat='wall')
    s.roof_hip(-9.15,-8.3,-7.6,-4.4,7.0,7.9,inset=0.7,over=0.2)
    W(((-9.15,-7.6),(-9.15,-4.4)),[0.25,0.55,0.85],0.9,1.6,4.4,'arch')
    # regular arched sash + pressed-tin hoods on front faces
    front=[(0.06,1.6,4.4),(0.06,5.2,7.6),(0.88,1.6,4.4),(0.88,5.2,7.6)]
    W(((-2.9,7.3),(12.6,7.3)),[0.06,0.88],1.0,1.6,4.4,'arch')
    W(((-2.9,7.3),(12.6,7.3)),[0.06,0.35,0.62,0.88],0.95,5.2,7.6,'arch')
    for u in (-1.97,2.53,6.71,10.74):
        s.box(u-0.68,u+0.68,7.3,7.52,7.72,7.95,mat='trim')  # tin hood
    W(((12.6,-11.5),(12.6,7.3)),[0.2,0.45,0.7,0.9],1.0,1.6,4.4,'arch')
    W(((12.6,-11.5),(12.6,7.3)),[0.2,0.45,0.7,0.9],0.95,5.2,7.6,'arch')
    W(((-8.3,0.7),(-2.9,0.7)),[0.3,0.7],1.0,1.6,4.4,'arch')
    W(((-8.3,0.7),(-2.9,0.7)),[0.3,0.7],0.95,5.2,7.6,'arch')
    W(((-8.3,-11.5),(-8.3,0.7)),[0.15,0.85],1.0,1.6,4.4,'arch')
    W(((12.6,-11.5),(-8.3,-11.5)),[0.15,0.38,0.62,0.85],1.0,1.6,4.4,'arch')
    W(((12.6,-11.5),(-8.3,-11.5)),[0.15,0.38,0.62,0.85],0.95,5.2,7.6,'arch')
    # bargeboard lattice + pendant at front gable (apex u=4.85, v=7.3, ridge 11.2)
    for i in range(11):
        tt=i/10
        s.box(-2.75+7.6*tt,-2.05+7.6*tt,7.3,7.66,8.05+3.05*tt,8.48+3.05*tt,mat='trim')
        s.box(12.45-7.6*tt,13.15-7.6*tt,7.3,7.66,8.05+3.05*tt,8.48+3.05*tt,mat='trim')
    for i in range(6):  # lattice loops under apex
        s.box(3.72+i*0.42,4.02+i*0.42,7.34,7.62,9.95,10.85,mat='trim')
    s.box(4.68,5.02,7.34,7.62,8.95,11.15,mat='trim')  # pendant drop
    s.box(4.55,5.15,7.34,7.62,8.72,9.0,mat='trim')    # pendant foot
    s.band(-2.9,12.6,-11.5,7.3,7.65,8.0,mat='trim',off=0.09)
    s.brackets(((-2.9,7.42),(12.6,7.42)),7.65,n=14)
    s.brackets(((-6.0,5.72),(-1.6,5.72)),13.25,n=7)
    for cu,cv,h0,h1 in ((10.8,-9.5,8.6,12.4),(-6.5,-9.8,8.2,11.4)):
        s.chimney(cu,cv,h0,h1,w=1.0)
        s.box(cu-0.66,cu+0.66,cv-0.66,cv+0.66,h1-0.8,h1-0.42,mat='wall')
    s.dormer(-2.2,-2.0,'W',8.4,w=1.2,h=1.5,depth=1.3)
    s.dormer(11.9,-2.0,'E',8.4,w=1.2,h=1.5,depth=1.3)
    s.steps(((-7.6,7.5),(-0.6,7.5)),0.5,w=2.4,top=1.15,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0 m / total 17.4 m (4.5-storey mansarded tower apex) from nomination description + photo proportion; Overture height 5.888124942779541 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
