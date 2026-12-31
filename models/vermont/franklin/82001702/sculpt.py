#!/usr/bin/env python3
"""Fletcher Union Church (82001702), Fletcher, Franklin County, VT.
Evidence: Wood-frame meetinghouse, clapboard post-and-beam, rectangular 3x3 bays 56x38ft, bilateral symmetry (Section 7).
Evidence: Centred projecting two-tier belltower on gabled west facade housing entrance; steep sheet-metal gable, wide eaves/frieze.
Evidence: Large 6/6 sash, louvered belfry originally spire/weathervane, paired rear chimneys; photos confirm white church/tower.
Match: confident by exact name Fletcher Union Church despite 30.7m point offset. Chosen 01e0673a-3c31-4ad0-878e-308298f31896 score 34.3 dist 30.7m.
Footprint problem: point offset; rectangle excludes projecting tower depth, modelled at front edge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -27.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="82001702"; NAME='Fletcher Union Church'; GERS="01e0673a-3c31-4ad0-878e-308298f31896"
ANG=-27.8; EAVE=6.6; TOTAL=14.05
WALL=[0.95, 0.94, 0.9]; ROOF=[0.58, 0.6, 0.62]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.91183845, 44.68257645)
FOOTPRINTS=[
 {'gersId': '01e0673a-3c31-4ad0-878e-308298f31896', 'version': 2, 'outline': [[-72.9119724, 44.6825613], [-72.9117812, 44.682489], [-72.9117045, 44.6825916], [-72.9118957, 44.6826639], [-72.9119724, 44.6825613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b2367cc15d3a52c0f4812e2b5e574640e3c6889f5a3a52c09b70afcc5b5746406dc7d45d593a52c01d435b295f5746403c37c87f5c3a52c07554da8761574640b2367cc15d3a52c0f4812e2b5e574640",-72.91183845,44.68257645)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def LOUVER(seg,t,w,h0,h1):
        P(seg,t,w,h0,h1,mat="accent",off=0.1)
        for i in range(5):
            hh=h0+(h1-h0)*(i+0.5)/5; P(seg,t,w*0.92,hh-0.045,hh+0.045,mat="trim",off=0.13)
    # stage-5: projecting two-tier belltower, wide eaves, tall 6/6 sash
    s.walls(-8.6,8.6,-6.4,6.4,0,6.6,mat="wall"); s.roof_gable(-8.6,8.6,-6.4,6.4,6.6,10.4,axis="u",over=0.6)
    for seg in [((-8.6,-6.4),(8.6,-6.4)),((8.6,6.4),(-8.6,6.4))]:
        W(seg,[0.2,0.5,0.8],1.25,1.15,5.85)  # tall 6/6 sash, 3 bays
    W(((8.6,-6.4),(8.6,6.4)),[0.22,0.5,0.78],1.2,1.15,5.85)
    W(((-8.6,-6.4),(-8.6,6.4)),[0.14,0.86],1.15,1.15,5.85)
    s.band(-8.6,8.6,-6.4,6.4,6.1,6.6,mat="trim",off=0.14)  # wide frieze under eaves
    # centred projecting two-tier belltower housing the entrance
    s.walls(-10.7,-7.5,-2.15,2.15,0,8.75,mat="wall"); s.band(-10.7,-7.5,-2.15,2.15,8.3,8.75,mat="trim",off=0.13)
    tfront=((-10.7,-2.15),(-10.7,2.15))
    s.win(tfront,0.5,1.55,0.25,3.55,"door"); W(tfront,[0.5],1.25,4.35,7.6,kind="arch")
    s.steps(tfront,0.5,w=2.6,top=0.5,n=3)
    s.walls(-10.25,-7.95,-1.7,1.7,8.75,11.55,mat="wall")
    LOUVER(((-10.25,-1.7),(-10.25,1.7)),0.5,1.5,9.25,11.05)
    LOUVER(((-10.25,-1.7),(-7.95,-1.7)),0.5,1.3,9.25,11.05)
    LOUVER(((-7.95,1.7),(-10.25,1.7)),0.5,1.3,9.25,11.05)
    s.roof_hip(-10.5,-7.7,-1.95,1.95,11.55,13.35,0.95)
    s.cyl(-9.1,0,0.08,13.25,14.05,mat="trim",seg=8)  # weathervane finial
    for v in (-1.9,1.9): s.chimney(7.45,v,8.35,10.95,w=0.75,mat="roof")  # paired rear chimneys, seated on slope
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 10.4m/tower 13.2m; Overture height 6.2m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
