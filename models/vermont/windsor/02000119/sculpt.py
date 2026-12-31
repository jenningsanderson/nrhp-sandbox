#!/usr/bin/env python3
"""Atherton Farmstead (02000119), Cavendish, Windsor County, VT.
Evidence: c.1785 symmetrical five-bay 1.5-story timber Cape Cod farmhouse, clapboard, asphalt side-gable boxed-eave roof, large square brick ridge chimney (Section 7).
Evidence: Rear two-bay projection under shared roof, shed dormer rear slope, 12/12 windows, centered door with 3/4 sidelights; c.1840 connected shed west.
Evidence: Detached carriage shed and Early Barn separate, not modelled. Photos viewed.
Match: weak polygon reassigned: 5d38ed93 (104m2 L-plan) is farmhouse+connected shed; top 28.9m2 candidate is outbuilding, rejected. Chosen 5d38ed93-cee9-481e-8721-fd6a663f4086 score 30.0 dist 203.3m.
Footprint problem: assumptive within farm polygon; plan/dimensions converge on Cape house, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 40.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="02000119"; NAME='Atherton Farmstead'; GERS="5d38ed93-cee9-481e-8721-fd6a663f4086"
ANG=40.9; EAVE=3.0; TOTAL=5.6
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.54722693333333, 43.41271546666667)
FOOTPRINTS=[
 {'gersId': '5d38ed93-cee9-481e-8721-fd6a663f4086', 'version': 1, 'outline': [[-72.5472621, 43.4126408], [-72.5471171, 43.4127328], [-72.5471801, 43.4127858], [-72.5472581, 43.4127368], [-72.5472381, 43.4127198], [-72.5473061, 43.4126768], [-72.5472621, 43.4126408]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000c7759d57062352c0657fea69d1b4454045e570f7032352c046feaa6dd4b4454069a1aeff042352c069a0432ad6b44540267ed646062352c087ed388fd4b4454003a8f3f2052352c0b1b49d00d4b44540af192a10072352c0b2e8e797d2b44540c7759d57062352c0657fea69d1b44540",-72.54722693333333,43.41271546666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.6,8.0,-4.4,1.0,0,3.0)
    s.roof_gable(-7.6,8.0,-4.4,1.0,3.0,5.6,axis='u')
    s.walls(-0.4,8.0,1.0,3.4,0,2.6)
    s.roof_shed_v(-0.4,8.0,1.0,3.4,3.7,2.75)
    # stage-2 identity/openings
    W(((-7.6,-4.4),(8.0,-4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.9,2.6)
    W(((8.0,1.0),(-7.6,1.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.9,2.6)
    W(((-7.6,1.0),(-7.6,-4.4)),[0.25, 0.75],1.05,0.9,2.6)
    W(((8.0,-4.4),(8.0,1.0)),[0.25, 0.75],1.05,0.9,2.6)
    W(((-0.4,1.0),(8.0,1.0)),[0.167, 0.5, 0.833],1.05,0.9,2.4)
    W(((8.0,3.4),(-0.4,3.4)),[0.167, 0.5, 0.833],1.05,0.9,2.4)
    W(((-0.4,3.4),(-0.4,1.0)),[0.5],1.05,0.9,2.4)
    W(((8.0,1.0),(8.0,3.4)),[0.5],1.05,0.9,2.4)
    s.win(((-7.6,-4.4),(8.0,-4.4)),0.5,1.25,0.25,2.85,'door')
    s.chimney(0,-1.7,5.0,6.6,w=0.9,mat='roof')
    # stage-3 materials/refinement
    s.band(-7.6,8.0,-4.4,1.0,2.7,3.0,mat='trim',off=0.07)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: rear shed dormer only (no invented front dormers), sidelights
    s.walls(-2.6,2.6,0.1,1.05,3.3,4.6)
    s.roof_shed_v(-2.75,2.75,0.0,1.2,4.95,4.55)
    W(((-2.6,1.05),(2.6,1.05)),[0.25,0.5,0.75],0.9,3.55,4.45)
    for u in (-0.9,0.9):  # 3/4 sidelights flanking the centred door
        s.win(((-7.6,-4.4),(8.0,-4.4)),(u+7.6)/15.6,0.35,0.4,2.7)
    s.box(-1.15,1.15,-4.62,-4.4,2.85,3.05,mat='trim')  # door head trim
    s.band(-0.4,8.0,1.0,3.4,2.35,2.6,mat='trim',off=0.07)  # connected shed eave
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0m/ridge 5.6m Cape 1.5 stories; Overture height 6.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
