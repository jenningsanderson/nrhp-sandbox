#!/usr/bin/env python3
"""Montgomery House (92000997), Montgomery, Franklin County, VT.
Evidence: c.1803 Federal hotel, 2.5-story brick twin-gable-front main block 6x2 bays, original 2-story brick rear wing 3x4 bays (Section 7).
Evidence: Common-bond brick, sheet-metal twin gables joined by cross gable, brick pilasters/denticulated cornice, 6/6 sash/shutters.
Evidence: Twin front doors/balcony doors, 1987 one-story porch with Tuscan columns/balustrade; wood wing/barn ell beyond. Photos confirm.
Match: defensible weak match: nearest footprint 10.0m; named St Bartholomew footprint rejected. Chosen ef34c99c-67f1-4884-9dfe-26d26984bbd3 score 30.0 dist 10.0m.
Footprint problem: merged main/brick wing only; wood wing/barn/garage ells not captured, twin gables modelled over main block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -44.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="92000997"; NAME='Montgomery House'; GERS="ef34c99c-67f1-4884-9dfe-26d26984bbd3"
ANG=-44.1; EAVE=7.0; TOTAL=11.35
WALL=[0.52, 0.27, 0.2]; ROOF=[0.58, 0.6, 0.62]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-72.6400685875, 44.901398125)
FOOTPRINTS=[
 {'gersId': 'ef34c99c-67f1-4884-9dfe-26d26984bbd3', 'version': 1, 'outline': [[-72.639922, 44.9013845], [-72.6401478, 44.9015406], [-72.6402239, 44.9014854], [-72.6400835, 44.9013884], [-72.6401093, 44.9013697], [-72.6400513, 44.9013296], [-72.6400192, 44.9013529], [-72.6399917, 44.9013339], [-72.639922, 44.9013845]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006b7f677bf42852c0874f3a9160734640ce667a2ef82852c01382b0ae657346408627aa6df92852c02669a3df6373464064cdc820f72852c0347ff1b1607346406457ff8cf72852c07b8d131560734640c950ba99f62852c05875b1c45e734640f9331713f62852c0cfd325885f734640884dbf9ff52852c058a3c3e85e7346406b7f677bf42852c0874f3a9160734640",-72.6400685875,44.901398125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="roof"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.26)/L
        for t in ts:
            P(seg,t-d,0.44,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.44,h0,h1,mat=mat,off=0.09)
    # stage-5: twin gable fronts with white gables, two-story porch, twin doors
    s.walls(-15.5,-0.1,-1.6,7.0,0,7.0,mat="wall")
    s.roof_gable(-15.5,-0.1,-1.6,2.7,7.0,10.25,axis="u",over=0.35,gable="trim")  # twin gable 1, white gable
    s.roof_gable(-15.5,-0.1,2.7,7.0,7.0,10.25,axis="u",over=0.35,gable="trim")  # twin gable 2, white gable
    s.walls(-0.1,9.3,-4.5,7.0,0,6.2,mat="wall"); s.roof_gable(-0.1,9.3,-4.5,7.0,6.2,9.1,axis="u")
    front=((-15.5,-1.6),(-15.5,7.0))
    for t in (0.25,0.75):
        s.win(front,t,1.4,0.25,3.25,"door")  # twin front doors
        s.win(front,t,1.3,3.85,6.55,"door")  # balcony doors
    W(front,[0.5],1.1,1.05,3.25); W(front,[0.5],1.1,4.3,6.6)
    for seg in [((-15.5,-1.6),(-0.1,-1.6)),((-0.1,7.0),(-15.5,7.0))]:
        W(seg,[0.12,0.32,0.52,0.72,0.9],1.1,1.05,3.3); SH(seg,[0.12,0.32,0.52,0.72,0.9],1.1,1.05,3.3)
        W(seg,[0.12,0.32,0.52,0.72,0.9],1.1,4.3,6.65); SH(seg,[0.12,0.32,0.52,0.72,0.9],1.1,4.3,6.65)
    for v in (-0.6,2.7,6.0): P(front,(v+1.6)/8.6,0.55,0.4,6.9,mat="wall",off=0.14)  # brick pilasters
    s.brackets(((-15.57,-1.6),(-15.57,7.0)),6.6,n=12)  # denticulated cornice
    s.band(-15.5,-0.1,-1.6,7.0,6.55,7.0,mat="trim",off=0.11)
    # two-story porch: decks, Tuscan columns both levels, balustrade
    s.box(-17.65,-15.4,-1.7,7.1,0,0.35,mat="trim")
    s.box(-17.65,-15.4,-1.7,7.1,3.45,3.78,mat="trim"); s.box(-17.65,-15.4,-1.7,7.1,6.65,6.98,mat="roof")
    for v in (-1.25,1.05,2.7,4.35,6.65):
        s.column(-17.35,v,0.35,3.45,r=0.15); s.column(-17.35,v,3.78,6.65,r=0.14)
    s.rail(((-17.5,-1.6),(-17.5,7.0)),3.85,4.75,n=16); s.rail(((-17.5,-1.6),(-17.5,7.0)),0.4,1.2,n=16)
    W(((-0.1,-4.5),(9.3,-4.5)),[0.18,0.5,0.82],1.05,1.0,3.1); W(((-0.1,-4.5),(9.3,-4.5)),[0.18,0.5,0.82],1.05,4.15,5.95)
    W(((9.3,7.0),(-0.1,7.0)),[0.18,0.5,0.82],1.05,1.0,3.1); W(((9.3,-4.5),(9.3,7.0)),[0.2,0.5,0.8],1.05,1.0,3.1)
    # wood wing / barn ell beyond the brick wing, pale clapboard
    s.walls(9.3,14.6,-0.5,6.2,0,4.6,mat="trim"); s.roof_gable(9.3,14.6,-0.5,6.2,4.6,7.3,axis="u")
    W(((9.3,-0.5),(14.6,-0.5)),[0.25,0.55,0.85],1.0,1.0,3.0); s.win(((14.6,-0.5),(14.6,6.2)),0.5,1.6,0.2,3.2,"door")
    s.chimney(-7.8,2.7,9.35,11.35,w=0.9,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m; Overture height 8.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
