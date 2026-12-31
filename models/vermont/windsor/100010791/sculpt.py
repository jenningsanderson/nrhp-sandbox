#!/usr/bin/env python3
"""Fletcher Memorial Library (100010791), Ludlow Village, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute: VT SHPO nomination form via web search 2026-12-30.
Evidence: 1901 red brick Renaissance Revival library, single story, Latin Cross plan, green slate roof, limestone quoining/cornice, arched windows with limestone festoons.
Evidence: Pedimented central entrance with Doric pilasters, broken pediment + Fletcher coat of arms; 1964 children's wing southwest, subservient brick with arched windows.
Match: confident (named, point-in-footprint, score 115). Chosen b34cf5a4-b947-42ba-a677-3f772c550559 score 115.0 dist 0.0m.
Footprint problem: footprint merges 1901 cross plan + 1964 wing; modelled as main + wing blocks, substitute sources, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -72.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100010791"; NAME='Fletcher Memorial Library'; GERS="b34cf5a4-b947-42ba-a677-3f772c550559"
ANG=-72.2; EAVE=5.6; TOTAL=8.8
WALL=[0.55, 0.3, 0.22]; ROOF=[0.32, 0.42, 0.36]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.69459946363637, 43.39663590909091)
FOOTPRINTS=[
 {'gersId': 'b34cf5a4-b947-42ba-a677-3f772c550559', 'version': 1, 'outline': [[-72.6946842, 43.3965776], [-72.6946594, 43.3965833], [-72.6946357, 43.3965291], [-72.694555, 43.3965477], [-72.6945771, 43.396598], [-72.6945509, 43.3966041], [-72.6945306, 43.3965577], [-72.6944117, 43.3965852], [-72.6944556, 43.3966854], [-72.6943877, 43.3967011], [-72.6944139, 43.3967609], [-72.6945104, 43.3967386], [-72.6945189, 43.396758], [-72.694591, 43.3967413], [-72.6945825, 43.3967218], [-72.6946876, 43.3966975], [-72.6946632, 43.396642], [-72.6947221, 43.3966284], [-72.694727, 43.3966395], [-72.6948438, 43.3966125], [-72.6948055, 43.396525], [-72.6946744, 43.3965553], [-72.6946842, 43.3965776]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000170000001103b8b4752c52c0c029070ec3b24540fa36b34c752c52c0e4d1d73dc3b2454095884be9742c52c0c7342e77c1b245407d91d096732c52c0ea663513c2b245403c4382f3732c52c05ad427b9c3b24540123a9e85732c52c0d17a53ecc3b245408f447930732c52c00e3d1867c2b245406d5dc53d712c52c0ef09c84dc3b245408aa1e6f5712c52c07de65196c6b24540a88f1bd9702c52c0c464051ac7b24540d298ff46712c52c06feaa80fc9b24540d7aebfdb722c52c0c9079854c8b245400d7d66ff722c52c0933655f7c8b245402446cf2d742c52c07c3c3e6bc8b24540ee77280a742c52c01d4eaac7c7b24540f3bbfac2752c52c0d673d2fbc6b24540056fa35c752c52c02a1c412ac5b24540bed3ae53762c52c018552bb8c4b245407c293c68762c52c0a1664815c5b2454004352152782c52c0a857ca32c4b245402ee57cb1772c52c0f085c954c1b2454094579d8b752c52c01a47f652c2b245401103b8b4752c52c0c029070ec3b24540",-72.69459946363637,43.39663590909091)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.6,10.4,-6.4,18.5,0,5.6)
    s.roof_gable(-8.6,10.4,-6.4,18.5,5.6,9.2,axis='v')
    s.walls(-3.6,6.6,-19.6,-6.4,0,4.6)
    s.roof_hip(-3.6,6.6,-19.6,-6.4,4.6,7.2,3.3)
    # stage-2 identity/openings
    W(((-8.6,-6.4),(10.4,-6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,4.6)
    W(((10.4,18.5),(-8.6,18.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,4.6)
    W(((-8.6,18.5),(-8.6,-6.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.4,4.6)
    W(((10.4,-6.4),(10.4,18.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.4,4.6)
    W(((-3.6,-19.6),(6.6,-19.6)),[0.167, 0.5, 0.833],1.05,1.2,3.8)
    W(((6.6,-6.4),(-3.6,-6.4)),[0.167, 0.5, 0.833],1.05,1.2,3.8)
    W(((-3.6,-6.4),(-3.6,-19.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.8)
    W(((6.6,-19.6),(6.6,-6.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.8)
    s.win(((10.4,-6.4),(10.4,18.5)),0.5,1.25,0.25,2.85,'door')
    s.box(10.4,12.2,0.4,6.4,0,7.4,mat='wall'); s.roof_gable(10.4,12.2,0.4,6.4,7.4,8.7,axis='u')
    for t in (0.25,0.5,0.75): s.win(((12.2,0.4),(12.2,6.4)),t,1.1,1.2,4.4,'arch')
    # stage-3 materials/refinement
    s.band(-8.6,10.4,-6.4,18.5,5.0,5.6,mat='trim',off=0.12); s.band(-8.6,10.4,-6.4,18.5,0,0.8,mat='trim',off=0.1)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: Latin Cross transept, pedimented Doric entrance, quoins/festoons
    s.walls(-11.6,-8.6,2.4,9.4,0,5.6)  # transept arm opposite entrance
    s.roof_gable(-11.6,-8.6,2.4,9.4,5.6,7.6,axis='u')
    W(((-11.6,2.4),(-11.6,9.4)),[0.3,0.7],1.1,1.4,4.6)
    s.win(((-11.6,2.4),(-11.6,9.4)),0.5,1.3,1.2,5.0,'arch')
    tri('trim',(12.28,0.2,7.4),(12.28,6.6,7.4),(12.28,3.4,8.9))  # entrance pediment
    s.box(12.05,12.32,0.2,6.6,6.95,7.4,mat='trim')  # entablature
    for v in (1.0,5.8):  # Doric pilasters
        s.column(12.45,v,0,6.95,r=0.24)
        s.box(12.2,12.7,v-0.34,v+0.34,6.45,6.95,mat='trim')
    s.win(((12.2,0.4),(12.2,6.4)),0.5,1.4,0.15,3.6,'door')
    s.win(((12.2,0.4),(12.2,6.4)),0.5,0.95,5.1,6.3,'disc')  # coat-of-arms roundel
    for u,v in ((-8.6,-6.4),(10.4,-6.4),(-8.6,18.5),(10.4,18.5)):  # limestone quoins
        for k in range(6):
            s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.25+k*0.92,0.72+k*0.92,mat='trim')
    for t in (0.2,0.4,0.6,0.8):  # festoon swags under cornice, entrance face
        v=-6.4+24.9*t; s.box(10.4,10.62,v-0.85,v+0.85,4.55,4.85,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/hip 8.8m single tall story; Overture height 9.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
