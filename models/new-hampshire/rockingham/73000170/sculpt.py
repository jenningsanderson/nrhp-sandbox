#!/usr/bin/env python3
"""Hart, Phoebe, House (73000170), The Hill (404 The Hill), Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed. c.1808-10 two-story house, rear chimneys on one length, early Federal doorway pediment/fanlight/attached columns middle of front facade, originally gable end to Deer St. Photo: light clapboard, side-gable roof, long 5-bay front door center-left, gable end 2 bays + attic window, 2 rear chimneys.
MATCH assumptive identity_held: generic NRHP point; REJECTED dea37a15 Moffatt-Ladd House (named other, 177m) and fbb0de7f 430m2 north across Deer. Chosen 1f8e4f79 160m2 (county pool, Beck candidates) center of Hill cluster behind/south of Sherburne footprint per published relative location, Overture height 7.94m matches gable total; area likely includes ell/merged edge, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 37.5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="73000170"; NAME="Hart, Phoebe, House"; GERS="1f8e4f79-7c11-4850-9a87-9b7b618a7af5"
ANG=37.5; EAVE=5.6; TOTAL=8.0
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.33, 0.31, 0.31, 1]; ACCENT=[0.45, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7602759,43.07852192857143)
FOOTPRINTS=[
 {'gersId': '1f8e4f79-7c11-4850-9a87-9b7b618a7af5', 'version': 2, 'outline': [[-70.7602931, 43.0785975], [-70.7604148, 43.0785235], [-70.7603089, 43.0784305], [-70.7602079, 43.0784919], [-70.7602452, 43.0785247], [-70.7602245, 43.0785373], [-70.7602369, 43.0785481], [-70.7602931, 43.0785975]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000f7f763a4a8b051c010069e7b0f8a45403e59d6a2aab051c0d63bdc0e0d8a4540e516a9e6a8b051c02541b8020a8a45404b2a093fa7b051c01ec0c7050c8a454039bc7bdba7b051c0d036ed180d8a45408d47a984a7b051c011829f820d8a454098adabb8a7b051c0db5438dd0d8a4540f7f763a4a8b051c010069e7b0f8a4540",-70.7602759,43.07852192857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.8,4.2,-3.6,3.6,0,EAVE)
    s.roof_gable(-7.8,4.2,-3.6,3.6,EAVE,TOTAL,axis='u',over=0.35)
    # rear ell is footprint-inferred, not nomination-documented: kept low/subordinate, flagged in README
    s.walls(-6.5,-1.0,3.6,6.9,0,3.6)
    s.roof_shed_v(-6.5,-1.0,3.6,6.9,4.2,3.6,over=0.25)
    for t in (0.3,0.7): s.win(((-6.5,6.9),(-6.5,3.6)),t,0.8,0.9,2.6); s.win(((-1.0,3.6),(-1.0,6.9)),t,0.8,0.9,2.6)
    F=((-7.8,-3.6),(4.2,-3.6)); Bk=((4.2,3.6),(-7.8,3.6)); Lf=((-7.8,3.6),(-7.8,-3.6)); Rt=((4.2,-3.6),(4.2,3.6))
    for t in (0.10,0.28,0.64,0.84):
        s.win(F,t,0.9,1.0,2.9); s.win(F,t,0.9,3.7,5.3)
    s.win(F,0.46,1.2,0.35,3.1,'arch'); s.win(F,0.46,0.9,3.7,5.3)
    for t in (0.3,0.75):  # rear rhythm unverified - sparser, ell covers center (stage-5)
        s.win(Bk,t,0.9,3.7,5.3)
    s.win(Bk,0.85,0.9,1.0,2.9)
    for t in (0.3,0.7):
        s.win(Lf,t,0.85,1.0,2.9); s.win(Lf,t,0.85,3.7,5.3); s.win(Rt,t,0.85,1.0,2.9); s.win(Rt,t,0.85,3.7,5.3)
    s.win(Lf,0.5,0.65,6.2,7.3); s.win(Rt,0.5,0.65,6.2,7.3)
    s.chimney(-5.2,2.4,6.8,9.0,w=1.0,mat='accent'); s.chimney(1.6,2.4,6.8,9.0,w=1.0,mat='accent')
    s.band(-7.8,4.2,-3.6,3.6,0,0.5,mat='roof',off=0.05)  # dark foundation per photo (stage-5)
    s.band(-7.8,4.2,-3.6,3.6,5.3,5.6,mat='trim',off=0.09)
    s.win(F,0.46,0.95,3.18,3.78,'arch')  # fanlight differentiated (stage-5)
    s.pyramid(-2.15,-3.92,1.05,0.2,3.82,4.25,mat='trim')  # pediment
    s.box(-3.15,-1.15,-4.08,-3.6,3.15,3.42,mat='trim')
    s.column(-2.95,-3.95,0.35,3.15,0.09); s.column(-1.35,-3.95,0.35,3.15,0.09)
    s.steps(F,0.46,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/total 8.0m from 2-story gable photo proportion; Overture height 7.94m corroborates total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
