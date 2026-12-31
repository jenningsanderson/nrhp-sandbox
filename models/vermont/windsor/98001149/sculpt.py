#!/usr/bin/env python3
"""Marsh, Joseph and Daniel, House (98001149), Hartford, Windsor County, VT.
Evidence: 1793 house 2.5-story 5x2-bay clapboard gable Georgian/Federal main block, post-and-beam brick nogging, brick-faced concrete foundation after 1960 move (Section 7).
Evidence: Former woodshed two-story gable + 1979 2.5-story 7x2-bay clapboard addition east.
Evidence: House moved 15ft north/84ft west, raised nine feet. Photos viewed.
Match: weak-assumptive defensible: sole near candidate 34.9m, 260m2 merged main+woodshed+addition; next candidates >200m. Chosen 9f4d2ed7-88ba-4138-8432-855cc0af9fd3 score 5.1 dist 34.9m.
Footprint problem: assumptive match (score 5.1); merged footprint sub-blocks, flagged for judge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 79.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="98001149"; NAME='Marsh, Joseph and Daniel, House'; GERS="9f4d2ed7-88ba-4138-8432-855cc0af9fd3"
ANG=79.4; EAVE=6.6; TOTAL=9.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.39636943333333, 43.648507725)
FOOTPRINTS=[
 {'gersId': '9f4d2ed7-88ba-4138-8432-855cc0af9fd3', 'version': 1, 'outline': [[-72.3963014, 43.6485598], [-72.3962889, 43.6485913], [-72.3963509, 43.6486004], [-72.3963509, 43.6486049], [-72.3963695, 43.6486049], [-72.3963757, 43.6485734], [-72.3964191, 43.6485779], [-72.3964378, 43.6485149], [-72.3965246, 43.6485285], [-72.3965308, 43.6485105], [-72.3965308, 43.6485015], [-72.3965122, 43.648497], [-72.3964007, 43.6484834], [-72.3964319, 43.6483619], [-72.3963637, 43.6483483], [-72.3963513, 43.6483573], [-72.3963452, 43.6483807], [-72.3963144, 43.6484995], [-72.3963139, 43.6485013], [-72.3962964, 43.6484995], [-72.3962705, 43.6484968], [-72.3962698, 43.6484991], [-72.396258, 43.6485373], [-72.396258, 43.6485553], [-72.3963014, 43.6485598]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000fa168c005d1952c00a40ed0104d3454024511ecc5c1952c02dfc2a0a05d345405f4f2ad05d1952c01516815605d345405f4f2ad05d1952c03fc3407c05d3454071e82d1e5e1952c03fc3407c05d34540761b2f385e1952c01b07037404d34540a08037ee5e1952c045b4c29904d345407c79a63c5f1952c0ff3b478902d34540cf43b7a8601952c010035dfb02d34540d476b8c2601952c06a4e5e6402d34540d476b8c2601952c017f4de1802d34540c3ddb474601952c0ed461ff301d3454023a70aa15e1952c0dc7f098101d34540d565e7235f1952c0783cd285fdd245409434da055e1952c06775bc13fdd2454089ced7d15d1952c0bacf3b5ffdd245404dfb41b85d1952c0c5ed8623fed24540c4bb12375d1952c076fc170802d34540d0dcf9345d1952c0ed74311702d34540716193eb5c1952c076fc170802d34540a777f17e5c1952c0c3c771f101d345401ed9017c5c1952c023febc0402d34540d1b1834a5c1952c03ade2e4503d34540d1b1834a5c1952c0e0922ddc03d34540fa168c005d1952c00a40ed0104d34540",-72.39636943333333,43.648507725)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-17.2,0.2,-4.5,2.0,0,6.6)
    s.roof_gable(-17.2,0.2,-4.5,2.0,6.6,9.8,axis='u')
    s.walls(0.2,10.8,-8.2,5.6,0,6.2)
    s.roof_gable(0.2,10.8,-8.2,5.6,6.2,9.2,axis='v')
    # openings / identity features
    W(((-17.2,-4.5),(0.2,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((0.2,2.0),(-17.2,2.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((-17.2,2.0),(-17.2,-4.5)),[0.25, 0.75],1.05,1.0,3.1)
    W(((0.2,-4.5),(0.2,2.0)),[0.25, 0.75],1.05,1.0,3.1)
    W(((-17.2,-4.5),(0.2,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,6.3)
    W(((0.2,2.0),(-17.2,2.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,6.3)
    W(((-17.2,2.0),(-17.2,-4.5)),[0.25, 0.75],1.05,4.1,6.3)
    W(((0.2,-4.5),(0.2,2.0)),[0.25, 0.75],1.05,4.1,6.3)
    W(((0.2,-8.2),(10.8,-8.2)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,1.35,3.25)
    W(((10.8,5.6),(0.2,5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,1.35,3.25)
    W(((0.2,5.6),(0.2,-8.2)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((10.8,-8.2),(10.8,5.6)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((0.2,-8.2),(10.8,-8.2)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,4.15,6.0)
    W(((10.8,5.6),(0.2,5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,4.15,6.0)
    W(((0.2,5.6),(0.2,-8.2)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    W(((10.8,-8.2),(10.8,5.6)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    s.win(((-17.2,-4.5),(0.2,-4.5)),0.5,1.25,0.25,2.85,'door')
    s.box(-10.5,-6.5,-6.1,-4.5,3.1,3.4,mat='roof')
    for u in (-10.3,-6.7): s.column(u,-5.9,0,3.1,r=0.12)
    for u in (-14,-3): s.chimney(u,-1.2,9.2,10.8,w=0.8,mat='accent')
    # materials / refinement
    s.band(-17.2,0.2,-4.5,2.0,6.1,6.6,mat='trim',off=0.1)

    # stage-5 fix: main/woodshed/addition partitions, porch, raised base
    for v in (-4.5,2.0):
        s.box(-14.68,-14.32,v-0.18,v+0.18,0,6.6,mat='trim')
        s.box(-2.68,-2.32,v-0.18,v+0.18,0,6.6,mat='trim')
    s.box(-17.2,-14.5,-4.62,2.12,0,5.2,mat='trim')
    s.roof_gable(-17.2,-14.5,-4.5,2.0,5.2,7.6,axis='v',gable='trim')
    s.win(((-17.2,-4.66),(-14.5,-4.66)),0.5,0.95,1.35,3.2)
    s.win(((-17.24,2.0),(-17.24,-4.5)),0.5,1.05,0.9,3.4,'door')
    for u in (2.6,5.5,8.4):
        s.box(u-0.14,u+0.14,-8.38,-8.02,0,6.2,mat='trim')
        s.box(u-0.14,u+0.14,5.42,5.78,0,6.2,mat='trim')
    s.roof_gable(-10.7,-6.3,-6.35,-4.5,3.4,4.85,axis='v',gable='trim',over=0.12)
    for u in (-10.35,-6.65): s.column(u,-6.1,0.9,3.4,r=0.14)
    s.rail(((-10.5,-6.2),(-6.5,-6.2)),0.95,1.85,n=9)
    for u in (-9.55,-7.45): s.box(u-0.14,u+0.14,-4.78,-4.46,0.9,3.9,mat='trim')
    s.band(-14.5,-2.5,-4.5,2.0,0,1.15,mat='accent',off=0.14)
    s.band(0.2,10.8,-8.2,5.6,0,1.0,mat='accent',off=0.12)
    for u in (-12.5,-10.5,-6.5,-4.5):
        s.win(((-14.5,-4.68),(-2.5,-4.68)),(u+14.5)/12.0,0.72,0.3,0.95)
    s.steps(((-10.6,-6.55),(-6.4,-6.55)),0.5,w=2.4,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.8m; Overture height 9.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
