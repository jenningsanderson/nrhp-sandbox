#!/usr/bin/env python3
"""Hand's Cove (80000324), Shoreham, Addison County, VT.
Evidence: Hand's Cove brick house 1841-42: 2.5-story 3x3-bay, entrance right side of gable-front south elevation, 7-course American common bond, shallow slate gable, moulded box cornice returns (Sec.7).
Evidence: Semi-elliptical multi-paned gable window, marble lintels, pilastered door, outside west chimney c.1955 with 1-story 2-bay Doric porch.
Evidence: 1.5-story clapboard east ell with gabled dormers and further ells; earlier frame house 38x30ft near shore is separate footprint, not modelled.
Match: reassigned within NRHP polygon: cbfb0988 complex is brick house+ells; d6c5f1ad is earlier frame house. Chosen cbfb0988-8227-4a98-b1e1-f2d5e79981ae score 30.0 dist 248.5m.
Footprint problem: complex: brick house+ells modelled, frame house separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="80000324"; NAME="Hand's Cove"; GERS="cbfb0988-8227-4a98-b1e1-f2d5e79981ae"
ANG=8.9; EAVE=6.8; TOTAL=9.8
WALL=[0.55, 0.3, 0.22]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-73.36184133888888, 43.867653955555554)
FOOTPRINTS=[
 {'gersId': 'cbfb0988-8227-4a98-b1e1-f2d5e79981ae', 'version': 1, 'outline': [[-73.3617924, 43.8677379], [-73.3618054, 43.8677959], [-73.3619054, 43.8677849], [-73.3618894, 43.8677129], [-73.3618404, 43.8677189], [-73.3618274, 43.8676589], [-73.3620304, 43.8676359], [-73.3620164, 43.8675739], [-73.3619584, 43.8675799], [-73.3619464, 43.8675229], [-73.3618284, 43.8675359], [-73.3618394, 43.8675889], [-73.3617753, 43.8675964], [-73.3617729, 43.8675967], [-73.3617114, 43.8676039], [-73.3617304, 43.8676888], [-73.3617319, 43.8676957], [-73.3617424, 43.8677429], [-73.3617924, 43.8677379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000003f7c4f9b275752c0f7ff160912ef45400921d6d1275752c02b0da1ef13ef4540bb4f4475295752c037bb5a9313ef454038712832295752c09ee85f3711ef4540c817a364285752c080cfb46911ef4540fd721c2e285752c0abca63720fef4540190a8e812b5752c0f3aa73b10eef454067a7d5462b5752c07cae5ba90cef4540cda090532a5752c05f95b0db0cef4540eab93b212a5752c0fa038afd0aef4540e5304e32285752c08f4d976a0bef4540df597160285752c0b2ef2f270def45400a809653275752c04c101a660def454010858549275752c00b4f9e680def4540c9659247265752c0e73004a50def4540047e4397265752c0818d356d10ef4540e01a8e9d265752c09e3017a710ef4540e66498c9265752c0096b083312ef45403f7c4f9b275752c0f7ff160912ef4540",-73.36184133888888,43.867653955555554)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-2.8,5.3,-7.1,7.1,0,6.8)  # stage-5: brick main block no longer stretches through ells
    s.roof_gable(-2.8,5.3,-7.1,7.1,6.8,9.8,axis='v')
    s.walls(-15.3,-2.8,-6.6,0.4,0,4.4)
    s.roof_gable(-15.3,-2.8,-6.6,0.4,4.4,7.0,axis='u')
    s.walls(-10.6,-1.0,-13.1,-6.6,0,3.6)
    s.roof_gable(-10.6,-1.0,-13.1,-6.6,3.6,5.8,axis='u')
    # stage-2 identity/openings
    W(((-2.8,-7.1),(5.3,-7.1)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((5.3,7.1),(-2.8,7.1)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((-2.8,7.1),(-2.8,-7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((5.3,-7.1),(5.3,7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((-2.8,-7.1),(5.3,-7.1)),[0.167, 0.5, 0.833],1.05,4.4,6.4,'rect')
    W(((5.3,7.1),(-2.8,7.1)),[0.167, 0.5, 0.833],1.05,4.4,6.4,'rect')
    W(((-2.8,7.1),(-2.8,-7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((5.3,-7.1),(5.3,7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((-15.3,-6.6),(-2.8,-6.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((-2.8,0.4),(-15.3,0.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((-15.3,0.4),(-15.3,-6.6)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((-2.8,-6.6),(-2.8,0.4)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((-10.6,-13.1),(-1.0,-13.1)),[0.167, 0.5, 0.833],1.05,1.0,2.8,'rect')
    W(((-1.0,-6.6),(-10.6,-6.6)),[0.167, 0.5, 0.833],1.05,1.0,2.8,'rect')
    W(((-10.6,-6.6),(-10.6,-13.1)),[0.25, 0.75],1.05,1.0,2.8,'rect')
    W(((-1.0,-13.1),(-1.0,-6.6)),[0.25, 0.75],1.05,1.0,2.8,'rect')
    s.win(((-2.8,-7.1),(5.3,-7.1)),0.7,1.35,0.2,2.9,'door')
    # stage-5: clapboard east ell in trim material + open Doric porch (no solid box)
    s.walls(5.3,9.5,-7.1,1.5,0,4.4,mat='trim'); s.roof_gable(5.3,9.5,-7.1,1.5,4.4,6.2,axis='v')
    s.box(5.2,9.6,1.5,8.7,3.2,3.5,mat='roof')
    for v in (-6,-2,2,6): s.column(9.3,v,0,3.2,r=0.16)
    pass  # stage-5: semi-elliptical gable window below
    # stage-3 materials/refinement
    s.chimney(5.6,4.0,6.0,10.6,w=0.9,mat='accent'); s.band(-2.8,5.3,-7.1,7.1,6.35,6.8,mat='trim',off=0.11)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: marble lintels, semi-elliptical gable window, dormers, Doric porch
    for seg,zs in [(((-2.8,-7.1),(5.3,-7.1)),(3.25,6.45))]:
        for t in (0.167,0.5,0.833):
            for z in zs: POLY(seg,t,1.45,[(-.5,z),(.5,z),(.5,z+0.22),(-.5,z+0.22)],'trim')
    s.win(((-2.8,-7.1),(5.3,-7.1)),0.5,2.3,7.35,8.75,'arch')
    for t in (0.35,0.5,0.65):
        POLY(((-2.8,-7.1),(5.3,-7.1)),t,0.09,[(-.5,7.4),(.5,7.4),(.5,8.55),(-.5,8.55)],'trim')
    for v in (-5.0,-2.0,0.5): s.dormer(9.5,v,'E',4.55,w=1.05,h=1.15,depth=1.2)
    for v in (-4.0,0.0,4.0): s.column(9.3,v,0,3.2,r=0.17)
    s.box(9.0,9.6,1.5,8.7,3.0,3.25,mat='trim')
    for t in (0.25,0.5,0.75): s.win(((9.5,-7.1),(9.5,1.5)),t,1.0,1.1,3.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 8.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
