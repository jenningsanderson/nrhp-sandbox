#!/usr/bin/env python3
"""Harrington House (83003230), Bethel, Windsor County, VT.
Evidence: Wood-frame mostly clapboard main block 2.5 stories hipped+gabled asphalt roof, granite foundation, similar-scale gable wing west (Section 7).
Evidence: Three-story octagonal northeast tower high pyramidal roof, shingled third story 16/1 sash; gabled pavilions southeast/south, imbricated shingles, bargeboards.
Evidence: Deep five-bay front porch wrapping southeast, pedimented dormers, four brick chimneys corbeled caps. Photos viewed.
Match: confident (named, point-in-footprint, score 115). Chosen 4633cee5-42d4-40a8-893a-cd05fcc48f97 score 115.0 dist 0.0m.
Footprint problem: footprint merges main+wing+tower; sub-blocks + tower modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 43.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83003230"; NAME='Harrington House'; GERS="4633cee5-42d4-40a8-893a-cd05fcc48f97"
ANG=43.2; EAVE=7.6; TOTAL=11.2
WALL=[0.88, 0.84, 0.76]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.63172881428571, 43.8215077)
FOOTPRINTS=[
 {'gersId': '4633cee5-42d4-40a8-893a-cd05fcc48f97', 'version': 1, 'outline': [[-72.6319057, 43.8214063], [-72.6318336, 43.8213512], [-72.631755, 43.8214048], [-72.6317052, 43.8213667], [-72.6315185, 43.8214939], [-72.6316022, 43.8215579], [-72.6316306, 43.8215385], [-72.6316705, 43.821569], [-72.6316789, 43.8215632], [-72.6316873, 43.8215646], [-72.6316947, 43.8215643], [-72.631711, 43.8215606], [-72.6317217, 43.8215502], [-72.6317236, 43.8215394], [-72.6317459, 43.821528], [-72.6317608, 43.8215344], [-72.6317729, 43.8215357], [-72.6317831, 43.8215347], [-72.6318092, 43.8215119], [-72.6318064, 43.8215001], [-72.6317883, 43.8214863], [-72.6319057, 43.8214063]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000fce99a24712852c03b9d75d723e94540e42032f66f2852c0e3433f0922e94540680586ac6e2852c08363e0ca23e94540a4ada5db6d2852c00043458b22e945406a1492cc6a2852c0872e4db626e945403a45a22b6c2852c09e222ccf28e94540c889c0a26c2852c0d4f36e2c28e9454045d61a4a6d2852c02634492c29e94540b044566d6d2852c06ecca1fb28e945401bb391906d2852c09246600729e945409e639baf6d2852c0d307dc0429e945408061f9f36d2852c05057d2e528e945401b6bda206e2852c0d982948e28e945402187d2286e2852c00fb0fb3328e9454074f85a866e2852c0c85f5ad427e9454044b9d9c46e2852c0fd440a0a28e94540f1ff99f76e2852c08cfff11428e94540982a62226f2852c0bc838e0c28e94540f7d3da8f6f2852c02de34b4d27e94540d3591c846f2852c093944fea26e94540b59f31386f2852c0574e8c7626e94540fce99a24712852c03b9d75d723e94540",-72.63172881428571,43.8215077)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-9.3,11.3,-12.7,-2.9,0,7.6)
    s.roof_hip(-9.3,11.3,-12.7,-2.9,7.6,11.2,3.1)
    s.walls(-18.0,-9.3,-6.9,1.5,0,6.8)
    s.roof_gable(-18.0,-9.3,-6.9,1.5,6.8,9.8,axis='u')
    # openings / identity features
    W(((-9.3,-12.7),(11.3,-12.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.4)
    W(((11.3,-2.9),(-9.3,-2.9)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.4)
    W(((-9.3,-2.9),(-9.3,-12.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4)
    W(((11.3,-12.7),(11.3,-2.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4)
    W(((-9.3,-12.7),(11.3,-12.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.6,7.2)
    W(((11.3,-2.9),(-9.3,-2.9)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.6,7.2)
    W(((-9.3,-2.9),(-9.3,-12.7)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.2)
    W(((11.3,-12.7),(11.3,-2.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.2)
    W(((-18.0,-6.9),(-9.3,-6.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-9.3,1.5),(-18.0,1.5)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-18.0,1.5),(-18.0,-6.9)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-9.3,-6.9),(-9.3,1.5)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-18.0,-6.9),(-9.3,-6.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((-9.3,1.5),(-18.0,1.5)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((-18.0,1.5),(-18.0,-6.9)),[0.167, 0.5, 0.833],1.05,4.2,6.4)
    W(((-9.3,-6.9),(-9.3,1.5)),[0.167, 0.5, 0.833],1.05,4.2,6.4)
    s.win(((-9.3,-12.7),(11.3,-12.7)),0.5,1.25,0.25,2.85,'door')
    s.cyl(9.5,-11.0,2.4,0,11.8,mat='wall',seg=8); s.cone(9.5,-11.0,2.9,11.8,15.2,mat='roof',seg=8)
    s.box(-9.3,11.3,-14.3,-12.7,3.6,3.9,mat='roof')
    for u in (-8,-3,2,7,11): s.column(u,-14.1,0,3.6,r=0.12)
    for u in (-14,-4,4): s.dormer(u,-12.3,'S',8.4,w=1.3,h=1.6,depth=1.5)
    s.chimney(0,-7.8,10.6,12.4,w=1.0,mat='accent')
    # materials / refinement
    s.band(-9.3,11.3,-12.7,-2.9,7.0,7.6,mat='trim',off=0.11)

    # stage-5 fix: pavilions, shingled tower story, chimneys, porch wrap
    for u in (-6.5,3.5):
        s.walls(u,u+4.4,-13.9,-12.2,0,7.6)
        s.roof_gable(u,u+4.4,-13.9,-7.0,7.6,10.6,axis='v',over=0.2)
        s.brackets(((u,-14.0),(u+4.4,-14.0)),7.55,n=7)
        for h0,h1 in ((1.0,3.4),(4.6,7.2)):
            s.win(((u,-13.92),(u+4.4,-13.92)),0.5,1.15,h0,h1)
    s.cyl(9.5,-11.0,2.48,8.4,11.8,mat='roof',seg=8)
    for du,dv in ((0,-2.5),(1.8,-1.8),(-1.8,-1.8),(2.5,0)):
        s.win(((9.5+du-0.45,-11.0+dv),(9.5+du+0.45,-11.0+dv)),0.5,0.62,8.9,11.3)
    for u,v in ((-6.0,-7.8),(5.5,-7.8),(-13.5,-2.7)):
        s.chimney(u,v,9.6,12.2,w=0.9,mat='accent')
        s.box(u-0.58,u+0.58,v-0.58,v+0.58,11.55,11.85,mat='trim')
    s.rail(((-9.1,-14.2),(11.1,-14.2)),0.15,1.05,n=28)
    s.box(11.3,12.9,-12.7,-4.0,3.6,3.9,mat='roof')
    for v in (-12.0,-9.0,-6.0,-4.4): s.column(12.7,v,0,3.6,r=0.12)
    s.rail(((12.8,-12.4),(12.8,-4.3)),0.15,1.05,n=12)
    for u in (-5.0,1.0,7.0): s.dormer(u,-3.3,'N',8.4,w=1.3,h=1.6,depth=1.5)
    for t in (0.2,0.4,0.6,0.8):
        s.win(((11.3,-2.88),(-9.3,-2.88)),t,1.0,1.0,3.4)
    for v in (-12.7,-2.9): s.box(-9.48,-9.12,v-0.18,v+0.18,0,7.6,mat='trim')
    s.band(-9.3,11.3,-12.7,-2.9,0,0.65,mat='accent',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/hip 11.2m, tower 15.2m; Overture height 10.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
