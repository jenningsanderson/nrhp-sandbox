#!/usr/bin/env python3
"""Langdon Meeting House (100004859), Five Walker Hill Rd., Langdon.
Evidence: NPS Text+Photos not digitized (placeholder PNG). Substitute nomination copy (historicdoc.com/reports/NR-LangdonMeetingHse.pdf via search) + Wikipedia: 1801-03 simplified Georgian/Greek Revival 1851, two-story wood frame 40x50ft, white pine clapboards, slate gable roof E-W, granite foundation, three-story 1851 steeple at west roof end (tower window, belfry paired louvered shutters all sides), west 5-bay gable facade center entry hip-roof porch square columns, south 7-bay facade center double-door pediment entry, 6/6 first floor 12/12 second.
MATCH: identity_held exact-name: candidate named 'Langdon Meeting House' class church 242.5m2 but 201.4m from NRHP point (point off; name+size 18.6x13.3 vs 15.2x12.2m converge); municipal office 1279m2 rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -10.8deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="100004859"; NAME="Langdon Meeting House"; GERS="504804f9-d289-48db-b4a1-8cdab023fa65"
ANG=-10.8; EAVE=6.4; TOTAL=15.6
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.2, 0.25, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.37951785,43.16695965)
FOOTPRINTS=[{'gersId': '504804f9-d289-48db-b4a1-8cdab023fa65', 'version': 2, 'outline': [[-72.3796139, 43.1670343], [-72.3796453, 43.1669168], [-72.3794218, 43.166885], [-72.3793904, 43.1670025], [-72.3796139, 43.1670343]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d96619984b1852c0b6e743616195454021e5cc1b4c1852c095939a875d954540ed985f72481852c0b398d87c5c954540a61aacee471852c0d5ec815660954540d96619984b1852c0b6e7436161954540",-72.37951785,43.16695965)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,7.6,-6.1,6.1,0,EAVE)
    s.roof_gable(-7.6,7.6,-6.1,6.1,EAVE,9.4,axis='u',over=0.35)
    s.walls(-7.5,-4.9,-1.4,1.4,6.0,11.0,mat='trim')
    s.walls(-7.2,-5.2,-1.05,1.05,11.0,13.2,mat='trim')
    s.pyramid(-6.2,0,1.3,1.3,13.2,TOTAL,mat='roof')
    s.band(-7.6,7.6,-6.1,6.1,0,0.7,mat='accent',off=0.08)
    W=((-7.6,-6.1),(-7.6,6.1)); S=((7.6,-6.1),(-7.6,-6.1)); N=((-7.6,6.1),(7.6,6.1))
    s.win(W,0.5,1.25,0.3,3.0,'door')
    for t in (0.16,0.34,0.66,0.84):
        s.win(W,t,0.95,1.2,3.2); s.win(W,t,0.95,3.9,5.9)
    s.win(W,0.5,0.9,4.2,6.0)
    s.win(S,0.5,1.6,0.3,3.1,'door')
    for t in (0.1,0.24,0.38,0.62,0.76,0.9):
        s.win(S,t,0.95,1.2,3.2); s.win(S,t,0.95,3.9,5.9); s.win(N,t,0.95,1.2,3.2); s.win(N,t,0.95,3.9,5.9)
    for seg in (((-7.2,-1.05),(-5.2,-1.05)),((-7.2,1.05),(-5.2,1.05)),((-7.2,-1.05),(-7.2,1.05))):
        s.win(seg,0.5,0.8,11.4,12.9)
    s.box(-9.3,-7.6,-1.8,1.8,3.3,3.55,mat='roof')
    s.column(-9.0,-1.5,0.3,3.3,0.1); s.column(-9.0,1.5,0.3,3.3,0.1)
    s.box(-1.5,1.5,-6.9,-6.1,3.35,3.6,mat='trim')
    s.band(-7.5,-4.9,-1.4,1.4,10.75,11.05,mat='trim',off=0.12)
    s.steps(S,0.5,w=2.6,top=0.3,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 15.6m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
