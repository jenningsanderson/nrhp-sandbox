#!/usr/bin/env python3
"""St. Bartholomew's Episcopal Church (88001467), Montgomery, Franklin County, VT.
Evidence: 1832-35 Gothic Revival former church, 1-story wood-frame clapboard rectangle, fieldstone foundation, slate gable roof (Section 7).
Evidence: Three-bay gable front 22ft, eaves sides 36ft, tall lancet windows, box cornice/Doric frieze.
Evidence: Central three-stage bell tower with crenelated parapet/clock, rear chancel wing/vestry sheds; photos confirm tower/chancel.
Match: reassigned-confident by exact name Saint Bartholomews Episcopal Church; NRHP point c.203m away is erroneous. Chosen e2d14596-80b7-4bc3-9ac8-3ddf9ed3f2cd score 23.5 dist 202.8m.
Footprint problem: point error; footprint merges church + chancel, tower at front edge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -44.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="88001467"; NAME="St. Bartholomew's Episcopal Church"; GERS="e2d14596-80b7-4bc3-9ac8-3ddf9ed3f2cd"
ANG=-44.2; EAVE=5.2; TOTAL=13.15
WALL=[0.95, 0.94, 0.9]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.18, 0.24, 0.36]; TEXTURE="clapboard"
ANCHOR=(-72.640471925, 44.9017230375)
FOOTPRINTS=[
 {'gersId': 'e2d14596-80b7-4bc3-9ac8-3ddf9ed3f2cd', 'version': 2, 'outline': [[-72.6405788, 44.9018706], [-72.6406896, 44.9017905], [-72.6404871, 44.9016499], [-72.6404546, 44.9016734], [-72.6404276, 44.9016546], [-72.6403672, 44.9016983], [-72.6403942, 44.901717], [-72.6403763, 44.90173], [-72.6405788, 44.9018706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b320393eff2852c0a91cee7e70734640cab8f30e012952c0f7ab00df6d734640a2009bbdfd2852c08978904369734640a8644a35fd2852c02956b2086a7346402b5d0bc4fc2852c0dca4fd6a69734640975bb5c6fb2852c0edad92d96a7346401463f437fc2852c0a59f70766b7346408b68e0ecfb2852c03ae97de36b734640b320393eff2852c0a91cee7e70734640",-72.640471925,44.9017230375)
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
    # stage-5: documented 22x36ft nave, three-stage clock tower, lancets, crenellation
    # Overture footprint is far larger than the documented church; model is rooted
    # at the tower/front edge at documented size (see footprint problem).
    s.walls(-16.4,-5.4,-3.35,3.35,0,5.2,mat="wall"); s.roof_gable(-16.4,-5.4,-3.35,3.35,5.2,8.55,axis="u",over=0.45)
    s.walls(-5.4,-2.5,-2.45,2.45,0,4.4,mat="wall"); s.roof_gable(-5.4,-2.5,-2.45,2.45,4.4,6.9,axis="u",over=0.35)  # chancel
    s.walls(-5.2,-2.7,2.45,4.6,0,3.4,mat="trim"); s.roof_shed_v(-5.2,-2.7,2.45,4.6,4.15,3.55)  # vestry shed
    s.box(-19.9,-2.3,-3.55,3.55,0,0.55,mat="roof")  # fieldstone foundation
    for seg in [((-16.4,-3.35),(-5.4,-3.35)),((-5.4,3.35),(-16.4,3.35))]:
        W(seg,[0.18,0.5,0.82],1.25,1.15,4.85,kind="gothic")  # tall lancets, 3 bays
    W(((-2.5,-2.45),(-2.5,2.45)),[0.5],1.6,1.15,4.3,kind="gothic")
    front=((-16.4,-3.35),(-16.4,3.35))
    W(front,[0.16,0.84],1.1,1.15,4.6,kind="gothic")  # three-bay gable front flanks
    s.band(-16.4,-5.4,-3.35,3.35,4.8,5.2,mat="trim",off=0.13)  # box cornice / Doric frieze
    s.brackets(((-16.4,-3.42),(-5.4,-3.42)),4.8,n=14); s.brackets(((-5.4,3.42),(-16.4,3.42)),4.8,n=14)
    # central three-stage bell tower with clock and crenelated parapet
    s.walls(-19.8,-16.2,-2.2,2.2,0,7.55,mat="wall"); s.band(-19.8,-16.2,-2.2,2.2,7.1,7.55,mat="trim",off=0.13)
    s.walls(-19.55,-16.45,-1.95,1.95,7.55,10.35,mat="wall"); s.band(-19.55,-16.45,-1.95,1.95,9.95,10.35,mat="trim",off=0.13)
    s.walls(-19.7,-16.3,-2.1,2.1,10.35,12.35,mat="wall")
    tfront=((-19.8,-2.2),(-19.8,2.2))
    s.win(tfront,0.5,1.5,0.25,3.55,"door"); s.win(tfront,0.5,1.15,4.35,7.0,"gothic")
    LOUVER(((-19.55,-1.95),(-19.55,1.95)),0.5,1.35,8.0,9.85)
    for seg in [((-19.7,-2.1),(-19.7,2.1)),((-19.7,-2.1),(-16.3,-2.1)),((-16.3,2.1),(-19.7,2.1))]:
        s.win(seg,0.5,1.55,10.75,12.15,"disc")  # clock faces
    for u in (-19.55,-18.55,-17.55,-16.55):
        s.box(u-0.3,u+0.3,-2.25,-1.85,12.35,13.15,mat="trim"); s.box(u-0.3,u+0.3,1.85,2.25,12.35,13.15,mat="trim")
    for v in (-1.35,0.0,1.35):
        s.box(-19.85,-19.45,v-0.3,v+0.3,12.35,13.15,mat="trim"); s.box(-16.55,-16.15,v-0.3,v+0.3,12.35,13.15,mat="trim")
    s.box(-19.7,-16.3,-2.1,2.1,12.2,12.4,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/ridge 8.8m/tower 14.8m; Overture height 5.2m eave scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
