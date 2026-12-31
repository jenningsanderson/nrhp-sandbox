#!/usr/bin/env python3
"""Robie's Country Store (00001038), 8 Riverside St., Hooksett.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1907 Late Victorian Boomtown store, 1.5-story clapboard gable block, facade 24'4in wide, west elevation 82'7in (main 64'7in + 24ft south storage shed), red clapboards/white trim/light-green asphalt roof, three-bay storefront with recessed porch/vestibule flanked by divided plate-glass display windows with transoms, two 1/1 second-story windows, bracketed/dentiled cornice, sign entablature 'Geo. A. Robie & Son', west one-story hipped bay (1x2 bays), brick stove chimney off ridge, loading dock south of bay. Photos viewed (front/west).
MATCH: REASSIGNED to named candidate 817f950d 'The Robie Store' 199.1m2, 8.2x24.5m, matching nomination 7.42m facade x ~25.2m length, despite 203.4m from NRHP point (point misplaced north near municipal/fire buildings). REJECTED top d3974477 (335m2, 14.1m) and 911f7845/5b0cb6dc/1838ba47 near point: wrong size/identity, municipal/fire/commercial neighbours, none named Robie or 8x25m store plan. identity_held: assumptive by name+dimensions convergence.
Anchor = footprint ring vertex-mean (-71.4641374,43.0964485), never NRHP point [-71.46581775499999, 43.09794749500003].
Frame: u at -13.7deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="00001038"; NAME="Robie's Country Store"; GERS="817f950d-6391-475d-bd2b-799433bb6888"
ANG=-13.7; EAVE=5.2; TOTAL=7.8
WALL=[0.55, 0.16, 0.13, 1]; ROOF=[0.35, 0.45, 0.38, 1]; ACCENT=[0.12, 0.12, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-71.4641374,43.0964485)
FOOTPRINTS=[
 {'gersId': '817f950d-6391-475d-bd2b-799433bb6888', 'version': 5, 'outline': [[-71.4640526, 43.0965475], [-71.4641508, 43.0965648], [-71.4642221, 43.0963495], [-71.4641239, 43.0963321], [-71.4640526, 43.0965475]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ec27ad09b3dd51c05a8121ab5b8c4540629a8ea5b4dd51c0eff8403c5c8c454026659cd0b5dd51c034be2f2e558c4540b0f2ba34b4dd51c00a87399c548c4540ec27ad09b3dd51c05a8121ab5b8c4540",-71.4641374,43.0964485)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.7,3.7,-5.0,12.3,0,5.2)  # main block, front +v (north)
    s.roof_gable(-3.7,3.7,-5.0,12.3,5.2,7.0,axis='v',over=0.35)
    s.walls(-3.7,3.7,-12.3,-5.0,0,3.1)  # south storage shed
    s.roof_gable(-3.7,3.7,-12.3,-5.0,3.1,4.6,axis='v',over=0.25)
    s.box(-4.1,4.1,11.85,12.3,0,7.8,mat='wall')  # Boomtown falsefront above gable apex
    s.walls(-4.1,-3.7,2.0,9.5,0,3.2)  # west kitchen bay inside footprint width
    s.roof_hip(-4.1,-3.7,2.0,9.5,3.2,4.1,1.6,over=0.2)

    F=((-4.1,12.3),(4.1,12.3))
    s.win(F,0.22,2.2,0.7,3.1); s.win(F,0.78,2.2,0.7,3.1)  # display windows
    s.win(F,0.5,1.15,0.15,2.9,'door')
    s.win(F,0.32,0.95,4.7,6.6); s.win(F,0.68,0.95,4.7,6.6)  # second-story 1/1
    for t in (0.3,0.55,0.8):
        s.win(((-4.1,2.0),(-4.1,9.5)),t,0.85,1.1,2.7)
    s.win(((-3.7,-12.3),(3.7,-12.3)),0.5,0.85,1.2,2.6)
    s.win(((-3.7,-5.0),(3.7,-5.0)),0.5,0.85,5.5,6.6)  # south gable window above shed
    for t in (0.35,0.65):
        s.win(((3.7,-2.0),(3.7,10.0)),t,0.85,1.2,2.8)

    s.box(-4.25,4.25,11.8,12.45,7.55,7.85,mat='trim')  # bracketed cornice cap
    s.brackets(((-4.1,12.45),(4.1,12.45)),7.55,n=9)
    s.box(-4.15,4.15,12.28,12.42,3.55,4.35,mat='accent')  # black sign entablature, lettering not modelled
    s.box(-4.15,4.15,12.28,12.42,3.35,3.55,mat='trim')
    for u in (-4.0,4.0): s.box(u-0.18,u+0.18,12.25,12.45,0,7.55,mat='trim')  # pilasters
    s.chimney(-1.6,3.5,5.8,8.1,w=0.85,mat='accent')
    s.box(-4.3,-3.6,-1.5,0.5,2.7,2.9,mat='roof')  # loading-dock pent roof, west
    s.band(-3.7,3.7,-5.0,12.3,0,0.55,mat='accent',off=0.05)  # brick foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/main ridge 7.0m/falsefront total 7.8m from 1.5-story + two-story facade form and photo proportion; footprint 8.2x24.5m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
