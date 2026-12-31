#!/usr/bin/env python3
"""Leicester Meeting House (88001043), Leicester, Addison County, VT.
Evidence: Leicester Meeting House 1829: late Federal brick, ~26ft to eaves, main block 42x50ft gable roof slate, projecting entrance bay 16ft10 across stepping 4ft out (Sec.7).
Evidence: Elliptical arched doorway, Palladian window above, tall round-arched windows in recessed brick bays, American common bond, fieldstone foundation.
Evidence: Originally no steeple; 1966 wood belfry aluminum steeple modelled; 1944 exterior chimney.
Match: confident (named Leicester Meeting House, score 41.8, 1.9m). Chosen 2845096d-837c-42ac-b5fc-85a2b10b0063 score 45.7 dist 19.3m.
Footprint problem: square Overture footprint vs documented 42x50ft+entrance bay; projection added
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -0.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="88001043"; NAME='Leicester Meeting House'; GERS="2845096d-837c-42ac-b5fc-85a2b10b0063"
ANG=-0.9; EAVE=7.9; TOTAL=18.5
WALL=[0.55, 0.3, 0.22]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-73.1081636, 43.866210550000005)
FOOTPRINTS=[
 {'gersId': '2845096d-837c-42ac-b5fc-85a2b10b0063', 'version': 2, 'outline': [[-73.1080646, 43.86628], [-73.1082593, 43.8662823], [-73.1082626, 43.8661411], [-73.1080679, 43.8661388], [-73.1080646, 43.86628]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000beb6c887ea4652c0e6965643e2ee4540393f6ab8ed4652c045cda156e2ee4540519841c6ed4652c0591c29b6ddee4540d50fa095ea4652c0fae5dda2ddee4540beb6c887ea4652c0e6965643e2ee4540",-73.1081636,43.866210550000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.6,7.6,-6.4,6.4,0,7.9)  # stage-5: documented 42x50ft
    s.roof_gable(-7.6,7.6,-6.4,6.4,7.9,11.4,axis='u')
    # stage-2 identity/openings
    W(((-7.6,-6.4),(7.6,-6.4)),[0.167, 0.5, 0.833],1.05,1.6,6.8,'arch')
    W(((7.6,6.4),(-7.6,6.4)),[0.167, 0.5, 0.833],1.05,1.6,6.8,'arch')
    W(((-7.6,6.4),(-7.6,-6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.6,6.8,'arch')
    W(((7.6,-6.4),(7.6,6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.6,6.8,'arch')
    s.win(((-7.6,6.4),(-7.6,-6.4)),0.5,1.35,0.2,2.9,'door')
    s.box(-9.2,-7.8,-2.6,2.6,0,7.9,mat='wall'); s.roof_gable(-9.2,-7.8,-2.6,2.6,7.9,9.6,axis='u',over=0.15)
    s.win(((-9.2,2.6),(-9.2,-2.6)),0.5,2.6,5.2,8.4,'arch')
    s.box(-1.7,1.7,-1.7,1.7,11.0,13.6,mat='trim'); s.box(-1.35,1.35,-1.35,1.35,13.6,16.2,mat='trim')
    s.win(((-1.35,1.35),(1.35,1.35)),0.5,1.3,14.0,15.8,'arch'); s.pyramid(0,0,1.55,1.55,16.2,18.5,mat='roof')
    # stage-3 materials/refinement
    s.chimney(7.7,-3.0,8.0,10.8,w=0.6,mat='accent'); s.band(-7.6,6.4,-7.6,6.4,7.45,7.9,mat='trim',off=0.12)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: Palladian window, recessed brick bays, louvered belfry
    seg=((-9.2,2.6),(-9.2,-2.6))
    s.win(seg,0.5,1.5,5.0,8.5,'arch')
    for t in (0.18,0.82): s.win(seg,t,0.85,5.2,7.6)
    POLY(seg,0.5,4.4,[(-.5,4.8),(.5,4.8),(.5,5.05),(-.5,5.05)],'trim')
    for sseg in [((-7.6,-6.4),(7.6,-6.4)),((7.6,6.4),(-7.6,6.4))]:
        for t in (0.05,0.37,0.63,0.95):
            POLY(sseg,t,0.6,[(-.5,0.8),(.5,0.8),(.5,7.45),(-.5,7.45)],'accent')
        for t in (0.21,0.5,0.79): s.win(sseg,t,1.3,1.6,6.9,'arch')
    for bseg in [((-1.35,1.35),(1.35,1.35)),((1.35,-1.35),(-1.35,-1.35)),
                 ((-1.35,-1.35),(-1.35,1.35)),((1.35,1.35),(1.35,-1.35))]:
        s.win(bseg,0.5,1.15,13.95,15.85,'arch')
    s.pyramid(0,0,1.15,1.15,17.6,18.5,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.9m documented 26ft, ridge 11.4m, steeple 18.5m; Overture height 17.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
