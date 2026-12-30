#!/usr/bin/env python3
"""Old Christ Church (SE of Laurel at jct. of SR 465 and 465A, Laurel).
Evidence: NPS Text Section 7 (p.2) + Photos exterior pp.7,9 (forms pp.6,8), interior box pews/barrel vault not modelled. Wood church patterned on brick Stepney Parish church; 'built of fine-grained, resinous heart-of-pine planks... Only the white window sashes are painted. The rest... weathered to the rich golden brown of old pine... windows protected by solid plank shutters' with wrought-iron T fasteners; west gallery, east altar. Photos: steep gable, cross on west gable, 4 tall arched windows with plank shutters each long side, 2 arched east-end windows, west end 2 doors + 2 upper windows (one shuttered), low brick foundation, horizontal weatherboard.
MATCH: top 69a0df45 (score 37.8, dist 2.2 m, 214.6 m2, 18.7x11.5 m, class church/religious) chosen; all other candidates score 0 and 87-294 m away, rejected.
Frame u at -171.4 deg (west, +u = west end), v south (+v = south side). Anchor footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000297"; NAME="Old Christ Church"; GERS="69a0df45-46dd-448f-bc29-d65164bc0ea2"
ANG=-171.4; EAVE=5.0; TOTAL=8.8
WALL=[0.45, 0.33, 0.21, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.53729195, 38.561219875)
FOOTPRINTS=[
 {'gersId': '69a0df45-46dd-448f-bc29-d65164bc0ea2', 'version': 1, 'outline': [[-75.5371958, 38.5612841], [-75.5374081, 38.5612589], [-75.5373881, 38.5611557], [-75.5371758, 38.5611808], [-75.5371958, 38.5612841]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001c237e6a61e252c0e5a14a28d8474340c086f1e464e252c0620be654d74743409db00e9164e252c064bb31f3d3474340f84c9b1661e252c05292bfc5d44743401c237e6a61e252c0e5a14a28d8474340",-75.53729195,38.561219875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-9.6,9.6,-6.0,6.0,0,0.45,mat='trim')  # low brick foundation
    s.walls(-9.35,9.35,-5.75,5.75,0.45,5.0)
    s.roof_gable(-9.35,9.35,-5.75,5.75,5.0,8.8,axis='u',over=0.4)
    def W(p,q,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    for v in (5.75,-5.75):
        W((-9.35,v),(9.35,v),[0.16,0.38,0.62,0.84],1.05,1.35,3.95,'arch')  # 4 arched each long side
    W((-9.35,-5.75),(-9.35,5.75),[0.3,0.7],1.05,1.35,3.95,'arch')  # east end
    W((9.35,5.75),(9.35,-5.75),[0.28,0.72],1.15,0.45,2.85,'door')  # west doors
    W((9.35,5.75),(9.35,-5.75),[0.28,0.72],0.9,4.15,5.85)
    s.steps(((9.35,3.0),(9.35,-3.0)),0.28,w=1.4,top=0.45,n=2)
    s.steps(((9.35,3.0),(9.35,-3.0)),0.72,w=1.4,top=0.45,n=2)
    # plank shutters flanking arched windows (solid boards, dark)
    for v,sgn in ((5.75,1),(-5.75,-1)):
        for u in (-6.36,-2.24,2.24,6.36):
            for du in (-0.85,0.85): s.box(u+du-0.28,u+du+0.28,v+sgn*0.02,v+sgn*0.14,1.35,3.8,mat='accent')
    for v in (-2.3,2.3):
        for dv in (-0.85,0.85): s.box(-9.49,-9.37,v+dv-0.28,v+dv+0.28,1.35,3.8,mat='accent')
    s.box(9.37,9.49,1.7,2.9,4.15,5.85,mat='accent')  # shuttered west upper window in photo
    # cross on west gable ridge
    s.box(9.15,9.35,-0.07,0.07,8.7,10.15,mat='accent'); s.box(9.15,9.35,-0.55,0.55,9.55,9.72,mat='accent')
    s.band(-9.35,9.35,-5.75,5.75,4.78,5.0,mat='trim',off=0.06)
    for h in (1.5,2.6,3.7): s.band(-9.35,9.35,-5.75,5.75,h,h+0.07,mat='trim',off=0.025)  # weatherboard courses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0/ridge 8.8 m from tall arched windows + steep gable in exterior photos over 11.5 m span; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
